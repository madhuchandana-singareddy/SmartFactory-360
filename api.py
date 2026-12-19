
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field

from src.rag_engine import answer_question
from src.analytics import run_analytics
from src.auth import login, USERS
from src.permissions import get_permissions, has_permission


app = FastAPI(
    title="AI Supply Chain RAG API",
    version="3.0.0",
    description="RAG, Analytics and Role-Based Access Control API"
)

security = HTTPBasic()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=1)


def get_current_user(
    credentials: HTTPBasicCredentials = Depends(security)
):
    user = login(
        credentials.username,
        credentials.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Basic"}
        )

    return user


@app.get("/")
def root():
    return {
        "success": True,
        "message": "AI Supply Chain RAG API is running"
    }


@app.get("/health")
def health():
    return {
        "success": True,
        "status": "healthy"
    }


@app.get("/login")
def user_login(
    user: dict = Depends(get_current_user)
):
    return {
        "success": True,
        "username": user["username"],
        "role": user["role"],
        "permissions": get_permissions(user["role"])
    }


@app.get("/admin/users")
def get_all_users(
    user: dict = Depends(get_current_user)
):
    if not has_permission(user["role"], "manage_users"):
        raise HTTPException(
            status_code=403,
            detail="Access denied. Admin only."
        )

    return {
        "success": True,
        "users": [
            {
                "username": username,
                "role": details["role"]
            }
            for username, details in USERS.items()
        ]
    }


@app.post("/ask")
def ask_question(
    request: QuestionRequest,
    user: dict = Depends(get_current_user)
):
    role = user["role"]

    if not has_permission(role, "use_chatbot"):
        raise HTTPException(
            status_code=403,
            detail="You do not have permission to use the chatbot"
        )

    try:
        question = request.question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty"
            )

        # First: Check role-restricted dataset analytics
        analytics_result = run_analytics(question, role)

        if analytics_result is not None:
            return {
                "success": True,
                "username": user["username"],
                "role": role,
                "question": question,
                "source": "dataset_analytics",
                **analytics_result
            }

        # Second: Use role-based Advanced RAG
        rag_result = answer_question(question, role)

        return {
            "success": True,
            "username": user["username"],
            "role": role,
            "question": question,
            "source": "advanced_rag",
            **rag_result
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing question: {str(error)}"
        )
