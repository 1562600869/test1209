from storage import load_data, save_data
from crew import get_crew


VALID_SHIFTS = ["上午班", "下午班", "全天班"]


def validate_shift(shift):
    return shift in VALID_SHIFTS


def get_shift_list():
    return VALID_SHIFTS


def validate_date(date_str):
    parts = date_str.split("-")
    if len(parts) != 3:
        return False
    try:
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        if month < 1 or month > 12:
            return False
        if day < 1 or day > 31:
            return False
        return True
    except ValueError:
        return False


def validate_month(month_str):
    parts = month_str.split("-")
    if len(parts) != 2:
        return False
    try:
        year, month = int(parts[0]), int(parts[1])
        if month < 1 or month > 12:
            return False
        return True
    except ValueError:
        return False


def schedule_crew(crew_id, date_str, shift):
    if not validate_shift(shift):
        return False, f"班次无效，只能是：{', '.join(VALID_SHIFTS)}"
    if not validate_date(date_str):
        return False, "日期格式无效，应为 YYYY-MM-DD"

    crew = get_crew(crew_id)
    if crew is None:
        return False, f"船员ID {crew_id} 不存在"

    if crew["license"] != "有效":
        return False, f"船员 {crew['name']} 的执照已过期，无法排班"

    data = load_data()
    for s in data["schedules"]:
        if s["crew_id"] == crew_id and s["date"] == date_str:
            return False, f"船员 {crew['name']} 在 {date_str} 已有排班"

    data["schedules"].append({
        "crew_id": crew_id,
        "date": date_str,
        "shift": shift
    })
    save_data(data)
    return True, f"排班成功：{crew['name']} {date_str} {shift}"


def add_trip(date_str, shift, passengers):
    if not validate_shift(shift):
        return False, f"班次无效，只能是：{', '.join(VALID_SHIFTS)}"
    if not validate_date(date_str):
        return False, "日期格式无效，应为 YYYY-MM-DD"

    try:
        p = int(passengers)
    except (ValueError, TypeError):
        return False, "乘客数必须是正整数"

    if p <= 0:
        return False, "乘客数必须是正整数"

    data = load_data()
    data["trips"].append({
        "date": date_str,
        "shift": shift,
        "passengers": p
    })
    save_data(data)
    return True, f"航次记录成功：{date_str} {shift} 乘客{p}人"


def monthly_report(month_str):
    if not validate_month(month_str):
        return False, "月份格式无效，应为 YYYY-MM", None

    data = load_data()
    report = {}
    for shift in VALID_SHIFTS:
        report[shift] = {"trips": 0, "passengers": 0}

    for trip in data["trips"]:
        if trip["date"].startswith(month_str + "-"):
            shift = trip["shift"]
            report[shift]["trips"] += 1
            report[shift]["passengers"] += trip["passengers"]

    total_trips = sum(r["trips"] for r in report.values())
    total_passengers = sum(r["passengers"] for r in report.values())

    result_lines = [f"===== {month_str} 月度报表 ====="]
    for shift in VALID_SHIFTS:
        result_lines.append(
            f"{shift}：航次 {report[shift]['trips']} 次，总乘客 {report[shift]['passengers']} 人"
        )
    result_lines.append(f"合计：航次 {total_trips} 次，总乘客 {total_passengers} 人")

    return True, "\n".join(result_lines), report


def crew_schedule(crew_id, month_str):
    if not validate_month(month_str):
        return False, "月份格式无效，应为 YYYY-MM", None

    crew = get_crew(crew_id)
    if crew is None:
        return False, f"船员ID {crew_id} 不存在", None

    data = load_data()
    schedules = []
    for s in data["schedules"]:
        if s["crew_id"] == crew_id and s["date"].startswith(month_str + "-"):
            schedules.append(s)

    schedules.sort(key=lambda x: x["date"])

    result_lines = [f"===== {crew['name']}（{crew_id}）{month_str} 排班 ====="]
    if len(schedules) == 0:
        result_lines.append("该月无排班记录")
    else:
        for s in schedules:
            result_lines.append(f"{s['date']} {s['shift']}")
    result_lines.append(f"合计：{len(schedules)} 个班次")

    return True, "\n".join(result_lines), schedules
