from app.infrastructure.database import get_student as get_student_from_db
from app.infrastructure.redis_cache import get_redis_cache


class GetStudentUseCase:
    def __init__(self, cache=None):
        self.cache = cache or get_redis_cache()

    def execute(self, nim: str):
        key = f"student:{nim}"
        cached = self.cache.get_cache(key)
        if cached:
            return {
                "status": "hit",
                "source": "Redis",
                "student": cached,
            }

        student_obj = get_student_from_db(nim)
        if student_obj is None:
            return {
                "status": "miss",
                "source": "Database",
                "student": None,
            }

        student_data = student_obj.to_dict()
        self.cache.set_cache(key, student_data)
        return {
            "status": "miss",
            "source": "Database",
            "student": student_data,
        }
