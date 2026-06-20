import argparse
import sys

from crew import add_crew, get_role_list, get_license_list
from operations import (
    schedule_crew,
    add_trip,
    monthly_report,
    crew_schedule,
    get_shift_list
)


def main():
    parser = argparse.ArgumentParser(description="观光游船船员排班与航次记录管理系统")
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    parser_add_crew = subparsers.add_parser("add-crew", help="添加船员")
    parser_add_crew.add_argument("crew_id", help="船员ID")
    parser_add_crew.add_argument("name", help="船员姓名")
    parser_add_crew.add_argument(
        "--role",
        required=True,
        choices=get_role_list(),
        help=f"职务：{'/'.join(get_role_list())}"
    )
    parser_add_crew.add_argument(
        "--license",
        required=True,
        choices=get_license_list(),
        help=f"执照状态：{'/'.join(get_license_list())}"
    )
    parser_add_crew.add_argument("--phone", required=True, help="联系电话")

    parser_schedule = subparsers.add_parser("schedule", help="排班")
    parser_schedule.add_argument("crew_id", help="船员ID")
    parser_schedule.add_argument("--date", required=True, help="排班日期（YYYY-MM-DD）")
    parser_schedule.add_argument(
        "--shift",
        required=True,
        choices=get_shift_list(),
        help=f"班次：{'/'.join(get_shift_list())}"
    )

    parser_trip = subparsers.add_parser("trip", help="记录航次")
    parser_trip.add_argument("--date", required=True, help="航次日期（YYYY-MM-DD）")
    parser_trip.add_argument(
        "--shift",
        required=True,
        choices=get_shift_list(),
        help=f"班次：{'/'.join(get_shift_list())}"
    )
    parser_trip.add_argument("--passengers", required=True, help="乘客数（正整数）")

    parser_monthly = subparsers.add_parser("monthly-report", help="月度报表")
    parser_monthly.add_argument("--month", required=True, help="月份（YYYY-MM）")

    parser_crew_schedule = subparsers.add_parser("crew-schedule", help="船员某月排班")
    parser_crew_schedule.add_argument("--crew", required=True, help="船员ID")
    parser_crew_schedule.add_argument("--month", required=True, help="月份（YYYY-MM）")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    if args.command == "add-crew":
        success, msg = add_crew(
            args.crew_id,
            args.name,
            args.role,
            args.license,
            args.phone
        )
        print(msg)
        sys.exit(0 if success else 1)

    elif args.command == "schedule":
        success, msg = schedule_crew(args.crew_id, args.date, args.shift)
        print(msg)
        sys.exit(0 if success else 1)

    elif args.command == "trip":
        success, msg = add_trip(args.date, args.shift, args.passengers)
        print(msg)
        sys.exit(0 if success else 1)

    elif args.command == "monthly-report":
        success, msg, _ = monthly_report(args.month)
        print(msg)
        sys.exit(0 if success else 1)

    elif args.command == "crew-schedule":
        success, msg, _ = crew_schedule(args.crew, args.month)
        print(msg)
        sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
