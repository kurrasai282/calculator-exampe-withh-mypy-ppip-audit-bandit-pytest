from fastapi import FastAPI
from pydantic import BaseModel, Field
from company_utils.formatting import make_operation_summary


class CalculationRequest(BaseModel):
    a: float = Field(..., description="First number", allow_inf_nan=False)
    b: float = Field(..., description="Second number", allow_inf_nan=False)


class CalculationResponse(BaseModel):
    service: str
    operation: str
    a: float
    b: float
    result: float
    summary: str


def build_app(service_name: str, operation: str, calculate):
    app = FastAPI(title=service_name, version="1.0.0")

    @app.get("/health")
    def health():
        return {"status": "ok", "service": service_name}

    @app.post("/calculate", response_model=CalculationResponse)
    def calculate_endpoint(payload: CalculationRequest):
        result = calculate(payload.a, payload.b)
        return CalculationResponse(
            service=service_name,
            operation=operation,
            a=payload.a,
            b=payload.b,
            result=result,
            summary=make_operation_summary(operation, payload.a, payload.b, result),
        )

    return app
