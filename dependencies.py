from fastapi import Header, HTTPException, Depends, status
import enum

class Role(str, enum.Enum):
    VIEWER = "Viewer"
    ANALYST = "Analyst"
    ADMIN = "Admin"

def get_user_id(x_user_id: str = Header(default="default_user", alias="X-User-Id")):
    if not x_user_id.strip():
        raise HTTPException(status_code=400, detail="X-User-Id header cannot be empty")
    return x_user_id.strip()

def get_role(x_role: str = Header(default="Viewer", alias="X-Role")):
    # A bit of a workaround until we implement JWT auth later
    try:
        # just to make sure we don't fail on weird casing from frontend
        clean_role = x_role.strip().capitalize()
        return Role(clean_role)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="Invalid X-Role. Must be Viewer, Analyst, or Admin."
        )

def verify_admin(role: Role = Depends(get_role)):
    if role != Role.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Admin privileges required"
        )
    return role

def verify_analyst_or_admin(role: Role = Depends(get_role)):
    if role not in [Role.ANALYST, Role.ADMIN]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Analyst or Admin privileges required"
        )
    return role
