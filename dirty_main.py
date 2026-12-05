from datetime import *
from application.salary import *
from application.db.people import *
from businesstimedelta import *

if __name__ == '__main__':
    print(f"\nCurrent date is {datetime.datetime.now().date()}")
    workday = WorkDayRule(
        start_time=time(9),
        end_time=time(18),
        working_days=[0, 1, 2, 3, 4]
    )
    lunch = LunchTimeRule(
        start_time=time(13),
        end_time=time(14),
        working_days=[0, 1, 2, 3, 4],
    )
    schedule = Rules([workday, lunch])
    work_start = datetime.datetime(2026, 12, 1, 9, 0)
    work_end = datetime.datetime.now()
    work_hours = schedule.difference(work_start, work_end)
    print(f"Work hours since {work_start.date()}: {work_hours.hours} hours and {work_hours.seconds} seconds")
    calculate_salary()
    get_employees()