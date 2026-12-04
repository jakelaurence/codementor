from enum import Enum

class Role(Enum):
    APPRENTICE = "apprentice"
    MENTOR = "mentor"
    ADMIN = "admin"

PERMISSIONS = {
    Role.APPRENTICE: ["VIEW_DIAGNOSTIC", "SUBMIT_DIAGNOSTIC", "VIEW_SKILL_PROFILE", "SEND_PAIRING_REQUEST", "VIEW_ACTIVE_PAIRS", "VIEW_PRACTICE"],
    Role.MENTOR: ["VIEW_INCOMING_REQUESTS", "ACCEPT_DECLINE_REQUEST", "SET_MASTERY", "VIEW_MENTEE_PROGRESS", "PROVIDE_FEEDBACK"],
    Role.ADMIN: ["VIEW_COHORT_PROGRESS", "MANAGE_USERS", "MANAGE_ROLES", "VIEW_AUDIT_LOG"]
}

def has_permission(user_role, permission):
    try:
        role = Role(user_role)
    except ValueError:
        return False
    return permission in PERMISSIONS.get(role, [])

def guard_route(requested_route, user_role):
    if user_role == Role.APPRENTICE.value and requested_route.startswith("/mentor"):
        return False
    if user_role == Role.MENTOR.value and requested_route.startswith("/apprentice"):
        return False
    # Admin can access everything
    return True
