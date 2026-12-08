# test_services.py
import pytest
from services import CourseService # מייבאים את המחלקה שאנו בודקים

# 1. יצירת "בסיס נתונים מזויף" לבדיקה
MOCK_DB_FOR_TESTS = {
    "cs": [
        {"id": "101", "name": "Intro", "prereqs": []},
    ],
    "math": [
        {"id": "901", "name": "Calculus", "prereqs": []},
    ]
}

# 2. שימוש ב-Fixture של PyTest:
# זהו "Setup" שרץ לפני כל פונקציית בדיקה ומכין לה את הסביבה.
@pytest.fixture
def service():
    """יוצר מופע חדש של CourseService עם ה-DB המזויף"""
    # מזריקים את ה-DB המזויף, לא את האמיתי מ-data.py!
    service = CourseService(db=MOCK_DB_FOR_TESTS)
    return service

# 3. כתיבת הבדיקה הראשונה
# שם הפונקציה חייב להתחיל ב-test_
def test_find_courses_by_dept_success(service):
    # ARRANGE (הכנה) - נעשה ע"י ה-fixture

    # ACT (פעולה)
    courses = service.find_courses_by_dept("cs")

    # ASSERT (בדיקה)
    assert courses is not None
    assert len(courses) == 1
    assert courses[0]["name"] == "Intro"

# 4. כתיבת בדיקת "מקרה קצה"
def test_find_courses_by_dept_not_found(service):
    # ARRANGE

    # ACT
    courses = service.find_courses_by_dept("physics")

    # ASSERT
    assert courses is None # מצפים לקבל None

def test_get_formatted_prereqs_empty(service):
    # ARRANGE
    course = MOCK_DB_FOR_TESTS["cs"][0] # הקורס "Intro"

    # ACT
    prereqs_str = service.get_formatted_prereqs(course)

    # ASSERT
    assert prereqs_str == "None"


# --- מעבדה 5: הלוגיקה שה-GUI צריך נכנסת ל-Service, עם בדיקה ---
def test_get_departments_sorted(service):
    assert service.get_departments() == ["cs", "math"]


def test_get_departments_empty_db():
    assert CourseService(db={}).get_departments() == []


# --- STU-501: Course search tests ---

MOCK_DB_FOR_SEARCH = {
    "cs": [
        {"id": "101", "name": "Intro to CS", "prereqs": []},
        {"id": "202", "name": "Data Structures", "prereqs": []},
        {"id": "303", "name": "Algorithms", "prereqs": []},
    ],
    "math": [
        {"id": "901", "name": "Calculus", "prereqs": []},
    ]
}


@pytest.fixture
def search_service():
    return CourseService(db=MOCK_DB_FOR_SEARCH)


def test_search_courses_partial_name(search_service):
    courses = search_service.search_courses("cs", "data")
    assert len(courses) == 1
    assert courses[0]["name"] == "Data Structures"


def test_search_courses_case_insensitive(search_service):
    courses = search_service.search_courses("cs", "DATA")
    assert len(courses) == 1
    assert courses[0]["name"] == "Data Structures"


def test_search_courses_whitespace(search_service):
    courses = search_service.search_courses("cs", "  algo  ")
    assert len(courses) == 1
    assert courses[0]["name"] == "Algorithms"


def test_search_courses_empty_query(search_service):
    courses = search_service.search_courses("cs", "")
    assert courses == MOCK_DB_FOR_SEARCH["cs"]


def test_search_courses_no_matches(search_service):
    courses = search_service.search_courses("cs", "xyz")
    assert courses == []


def test_search_courses_unknown_department(search_service):
    courses = search_service.search_courses("physics", "data")
    assert courses is None   