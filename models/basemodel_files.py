from pydantic import BaseModel

class customer_input_response(BaseModel):
    name: str
    contact: str
    email: str
    problem: str

class customer_feedback_response(BaseModel):
    OVERALL_STAR: int

class agent_feedback_response(BaseModel):
    PROBLEM: str
    PROBLEM_TYPE: str
    SOLUTION: str