class ApiClient:
    """Mock API client for CodeMentor frontend development.

    This layer simulates the backend contract until the Flask API is implemented.
    Every method returns plain Python dicts/lists mirroring expected JSON responses.
    """

    def __init__(self, use_mock_data=True):
        self.use_mock_data = use_mock_data

    # ------------------------------------------------------------------ #
    # Auth                                                               #
    # ------------------------------------------------------------------ #
    def login(self, username, password):
        if self.use_mock_data:
            if username == "apprentice":
                return {"user_id": 1, "username": "apprentice", "role": "apprentice", "token": "mock-token-a"}
            elif username == "mentor":
                return {"user_id": 2, "username": "mentor", "role": "mentor", "token": "mock-token-m"}
            elif username == "admin":
                return {"user_id": 3, "username": "admin", "role": "admin", "token": "mock-token-a"}
        return {"error": "Invalid credentials"}

    def register(self, username, password, role):
        """Mock user registration — returns profile on success."""
        if self.use_mock_data:
            return {"user_id": 99, "username": username, "role": role, "token": "mock-token-new"}
        return {"error": "Registration failed"}

    # ------------------------------------------------------------------ #
    # Apprentice data                                                    #
    # ------------------------------------------------------------------ #
    def get_skill_profile(self, user_id):
        if self.use_mock_data:
            return {
                "user_id": user_id,
                "strengths": ["functions", "control structures"],
                "weaknesses": ["OOP", "arrays"],
                "scores": {"OOP": 60, "arrays": 50, "functions": 85, "control structures": 90},
            }
        return {}

    def get_diagnostics(self):
        if self.use_mock_data:
            return {
                "questions": [
                    {"id": 1, "text": "What is an object in OOP?", "type": "multiple_choice"},
                    {"id": 2, "text": "Write a loop to iterate through an array.", "type": "coding"},
                ]
            }
        return {}

    def get_mentor_rankings(self, weak_topics):
        """Eligible mentors ranked by match score for weak topics."""
        if self.use_mock_data:
            return [
                {
                    "id": 101,
                    "name": "Sarah Chen",
                    "mastery": {"OOP": 92, "arrays": 88, "functions": 95},
                    "match_score": 90,
                    "availability": "Available",
                    "badge": "available",
                },
                {
                    "id": 102,
                    "name": "Marcus Rivera",
                    "mastery": {"OOP": 85, "arrays": 82, "functions": 78},
                    "match_score": 84,
                    "availability": "Busy",
                    "badge": "busy",
                },
                {
                    "id": 103,
                    "name": "Elena Popov",
                    "mastery": {"OOP": 70, "arrays": 90, "functions": 88},
                    "match_score": 65,
                    "availability": "Available",
                    "badge": "available",
                },
            ]
        return []

    def send_pairing_request(self, mentor_id):
        if self.use_mock_data:
            return {"success": True, "message": f"Pairing request sent to mentor {mentor_id}"}
        return {"success": False, "message": "Request failed"}

    def get_active_pairings(self, user_id):
        if self.use_mock_data:
            return [
                {
                    "mentor_name": "Sarah Chen",
                    "session_link": "https://zoom.example.com/j/123456",
                    "topic": "OOP",
                    "next_session": "2026-12-05 10:00 AM",
                },
                {
                    "mentor_name": "Marcus Rivera",
                    "session_link": "https://meet.google.com/abc-defg",
                    "topic": "Arrays",
                    "next_session": "2026-12-06 02:00 PM",
                },
            ]
        return []

    def get_practice_exercises(self, user_id):
        if self.use_mock_data:
            return [
                {"title": "OOP Basics: Classes & Objects", "topic": "OOP", "difficulty": "Easy", "link": "#"},
                {"title": "Array Manipulation & Filtering", "topic": "arrays", "difficulty": "Medium", "link": "#"},
                {"title": "Recursion Practice", "topic": "control structures", "difficulty": "Hard", "link": "#"},
            ]
        return []

    # ------------------------------------------------------------------ #
    # Mentor data                                                        #
    # ------------------------------------------------------------------ #
    def get_mentor_profile(self, user_id):
        """Mastery levels and availability schedule for a mentor."""
        if self.use_mock_data:
            return {
                "user_id": user_id,
                "name": "Marcus Rivera",
                "mastery": {
                    "OOP": 92,
                    "arrays": 88,
                    "functions": 95,
                    "control structures": 85,
                    "loops": 90,
                },
                "availability": {
                    "2026-12-02": ["09:00", "11:00", "14:00"],
                    "2026-12-04": ["10:00", "15:00"],
                    "2026-12-06": ["09:00", "10:00"],
                },
                "min_mastery": 80,
            }
        return {}

    def get_incoming_pairing_requests(self, mentor_id):
        """Pending pairing requests awaiting mentor decision."""
        if self.use_mock_data:
            return [
                {
                    "request_id": 501,
                    "apprentice_name": "Jamie Lim",
                    "apprentice_id": 11,
                    "topic": "OOP",
                    "message": "I need help understanding classes and objects.",
                    "created_at": "2026-12-01 10:00 AM",
                },
                {
                    "request_id": 502,
                    "apprentice_name": "Rafael Ngo",
                    "apprentice_id": 12,
                    "topic": "arrays",
                    "message": "Struggling with array filtering and mapping.",
                    "created_at": "2026-12-01 09:15 AM",
                },
            ]
        return []

    def get_active_mentees(self, mentor_id):
        """Current mentees assigned to this mentor."""
        if self.use_mock_data:
            return [
                {
                    "mentee_name": "Sarah Chen",
                    "mentee_id": 21,
                    "weak_topics": ["OOP", "arrays"],
                    "last_interaction": "2026-11-28",
                },
                {
                    "mentee_name": "Elena Popov",
                    "mentee_id": 22,
                    "weak_topics": ["OOP", "loops"],
                    "last_interaction": "2026-11-26",
                },
            ]
        return []

    def get_mentee_exercise_submissions(self, mentee_id):
        """Exercise submissions for a specific mentee (read-only for mentor feedback)."""
        if self.use_mock_data:
            return [
                {
                    "submission_id": 801,
                    "title": "OOP Basics: Classes & Objects",
                    "topic": "OOP",
                    "status": "submitted",
                    "submitted_at": "2026-11-29 02:00 PM",
                },
                {
                    "submission_id": 802,
                    "title": "Array Manipulation & Filtering",
                    "topic": "arrays",
                    "status": "draft",
                    "submitted_at": None,
                },
            ]
        return []

    # ------------------------------------------------------------------ #
    # Actions                                                            #
    # ------------------------------------------------------------------ #
    def accept_pairing_request(self, request_id):
        return {"success": True, "message": "Pairing request accepted."}

    def decline_pairing_request(self, request_id):
        return {"success": True, "message": "Pairing request declined."}

    def set_topic_mastery(self, topic, mastery_level):
        """Update mastery level for a topic (mentor-side)."""
        return {"success": True, "topic": topic, "mastery": mastery_level}

    def set_availability(self, date, slots):
        """Set availability time slots for a given date."""
        return {"success": True, "date": date, "slots": slots}

    def provide_feedback(self, submission_id, feedback_text):
        """Submit feedback on an exercise submission."""
        return {"success": True, "submission_id": submission_id}
