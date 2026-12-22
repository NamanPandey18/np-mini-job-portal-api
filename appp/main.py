from fastapi import FastAPI,Depends,HTTPException,Query
from appp import database,schemas,model
from pwdlib import PasswordHash
from sqlalchemy.orm import Session
import jwt
import os
from dotenv import load_dotenv
from datetime import datetime,timedelta,timezone
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm

load_dotenv("venv/.env")

app = FastAPI()

database.Base.metadata.create_all(bind=database.engine)

password_hash = PasswordHash.recommended()
ALGORITHM ="HS256"
SECRET_KEY = os.getenv("SECRET_KEY")
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# print(SECRET_KEY)

def hash_password(password : str):
    return password_hash.hash(password)

def verify_password(plain_password : str, hash_password : str):
    return password_hash.verify(plain_password,hash_password)

def create_access_token(data : dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc)+timedelta(minutes=30)
    to_encode.update({
        "exp":expire
    })

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

def verify_token(token : str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        user_id = payload.get("sub")
        if user_id is None:
            return None
        return user_id
    except jwt.InvalidAlgorithmError:
        return None
    except jwt.InvalidTokenError:
        return None
    
oauth_scheme = OAuth2PasswordBearer(tokenUrl="login")

@app.get("/")
def get_message():
    return {"Message":"Job Portal API Running"}

@app.post("/register",response_model=schemas.UserResponse)
def register_user(user:schemas.UserCreate, db : Session = Depends(database.get_db)):
    existing_user = db.query(model.Users).filter(model.Users.email== user.email).first()
    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )
    new_user = model.Users(
        username = user.username,
        email = user.email,
        password = hash_password(user.password),
        role = "applicant"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/login")
def user_login(form_data : OAuth2PasswordRequestForm = Depends(),db : Session = Depends(database.get_db)):
    existing_user = db.query(model.Users).filter(model.Users.email== form_data.username).first()
    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Email or Password not Found"
        )
    user_password = verify_password(form_data.password,existing_user.password)
    if not user_password :
        raise HTTPException(
            status_code=401,
            detail="Email or Password not Found"
        )
    access_token = create_access_token({"sub":str(existing_user.id)})
    return {
    "access_token": access_token,
    "token_type": "bearer"
    }

def get_current_user(
    token: str = Depends(oauth_scheme),
    db: Session = Depends(database.get_db)
):
    user_id = verify_token(token)

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid user ID"
        )

    user = db.get(model.Users, user_id)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user

def get_recruiter_user(current_user : model.Users = Depends(get_current_user)):
    if current_user.role != "recruiter":
        raise HTTPException (
            status_code=403,
            detail="Don't have permission"
        )
    return current_user

def get_applicant_user(current_user : model.Users = Depends(get_current_user)):
    if current_user.role != "applicant":
        raise HTTPException (
            status_code=403,
            detail="Don't have permission"
        )
    return current_user


@app.get("/profile",response_model=schemas.UserResponse)
def get_profile(
    current_user : model.Users = Depends(get_current_user)
    ):
    return current_user

@app.post("/jobs",response_model=schemas.JobResponse)
def create_jobs(job : schemas.JobCreate,user : model.Users = Depends(get_recruiter_user),db : Session = Depends(database.get_db)):
    new_job = model.Jobs(
        title = job.title,
        description = job.description,
        location = job.location,
        salary = job.salary,
        recruiter_id = user.id
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return new_job

@app.get("/jobs",response_model=list[schemas.JobResponse])
def get_all_jobs(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db:Session=Depends(database.get_db)):
    jobs = db.query(model.Jobs).offset(skip).limit(limit).all()
    return jobs

@app.get("/jobs/{job_id}",response_model = schemas.JobResponse)
def get_job(job_id : int , db:Session=Depends(database.get_db)):
    job = db.get(model.Jobs,job_id)
    if job is None:
        raise HTTPException(
            status_code= 404,
            detail="No job found"
    )
    return job

@app.put("/updatejobs/{job_id}")
def update_jobs(
        job_id : int,
        job : schemas.JobCreate,
        current_user : model.Users= Depends(get_recruiter_user),
        db : Session=Depends(database.get_db)
): 
    current_job = db.get(model.Jobs,job_id)
    if current_job is None :
        raise HTTPException(
            status_code=404,
            detail="Job Not Found"
        )
    
    if current_job.recruiter_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only update your own job"
        )
    
    current_job.title = job.title
    current_job.description = job.description
    current_job.location = job.location
    current_job.salary = job.salary
    current_job.recruiter_id = current_user.id

    db.commit()
    db.refresh(current_job)
    return{
        "Message" : "Job updated successfully",
        "Updated Job" : current_job
    }

@app.delete("/deletejobs/{job_id}")
def delete_jobs(
        job_id : int,
        db : Session=Depends(database.get_db),
        current_user : model.Users= Depends(get_recruiter_user)
):
    current_job = db.get(model.Jobs,job_id)
    if current_job is None :
        raise HTTPException(
            status_code=404,
            detail="Job Not Found"
        )
    if current_job.recruiter_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only delete your own job"
        )
    db.delete(current_job)
    db.commit()
    return{
        "Message":"Job Delete successfully"
    }

@app.post("/jobs/{job_id}/apply",response_model=schemas.ApplicationResponse)
def apply_jobs(
    job_id : int ,
    current_user: model.Users = Depends(get_applicant_user),
    db : Session = Depends(database.get_db)
):
    current_job = db.get(model.Jobs,job_id)
    if current_job is None :
        raise HTTPException(
            status_code=404,
            detail="Not Found"
        )
    existing_application = db.query(model.Applications).filter(
        model.Applications.job_id==job_id,
        model.Applications.applicant_id == current_user.id
    ).first()

    if existing_application :
        raise HTTPException(
            status_code=400,
            detail= "You have already applied for this job"
        )
    
    new_application = model.Applications(
        applicant_id = current_user.id,
        job_id = current_job.id
    )
    db.add(new_application)
    db.commit()
    db.refresh(new_application)
    return new_application

@app.get("/applications/my",response_model=list[schemas.ApplicationResponse])
def get_applications(
    current_user : model.Users = Depends(get_applicant_user),
    db : Session = Depends(database.get_db)
):
    applications = db.query(model.Applications).filter(
        current_user.id == model.Applications.applicant_id
    ).all()

    return applications


@app.get("/jobs/{job_id}/applications", response_model=list[schemas.ApplicationResponse])
def get_recuriter_application(
    job_id : int,
    current_user : model.Users = Depends(get_recruiter_user),
    db : Session = Depends(database.get_db)
):
    current_job = db.get(model.Jobs,job_id)
    if current_job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )
    
    if current_user.id != current_job.recruiter_id:
        raise HTTPException(
            status_code=403,
            detail="You can not see other recruiters applications"
        )
    
    applications = db.query(model.Applications).filter(
        model.Applications.job_id == job_id
    ).all()

    return applications
    
@app.patch("/applications/{application_id}",response_model=schemas.ApplicationResponse)
def update_status(
    application_id : int,
    status : schemas.ApplicationStatusUpdate,
    current_user : model.Users = Depends(get_recruiter_user),
    db : Session = Depends(database.get_db)
):
    current_application = db.get(model.Applications,application_id)

    if current_application is None:
        raise HTTPException(
            status_code=404,
            detail= "Not Found"
        )
    
    current_job = db.get(model.Jobs,current_application.job_id)

    if current_job is None:
        raise HTTPException(
            status_code=404,
            detail= "Not Found"
        )    
    
    current_recruiter_id = current_job.recruiter_id

    if current_recruiter_id != current_user.id :
        raise HTTPException(
            status_code=403,
            detail="You can change only your job status"
        )
    
    current_application.status = status.status
    db.commit()
    db.refresh(current_application)

    return current_application