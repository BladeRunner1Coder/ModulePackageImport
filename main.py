from datetime import datetime, time
from application import salary
import application.db.people
import businesstimedelta

if __name__ == '__main__':
    print(f"\nCurrent date is {datetime.now().date()}")
    workday = businesstimedelta.WorkDayRule(
        start_time=time(9),
        end_time=time(18),
        working_days=[0, 1, 2, 3, 4]
    )
    lunch = businesstimedelta.LunchTimeRule(
        start_time=time(13),
        end_time=time(14),
        working_days=[0, 1, 2, 3, 4],
    )
    schedule = businesstimedelta.Rules([workday, lunch])
    work_start = datetime(2026, 12, 1, 9, 0)
    work_end = datetime.now()
    work_hours = schedule.difference(work_start, work_end)
    print(f"Work hours since {work_start.date()}: {work_hours.hours} hours and {work_hours.seconds} seconds")
    salary.calculate_salary()
    application.db.people.get_employees()