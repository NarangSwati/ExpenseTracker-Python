
import argparse
from datetime import date
from .logic import add_expense, list_expenses, summary_by_category, archive_expenses, update_expense_logic, delete_expense_logic


def parse_date(s: str | None):
    if not s:
        return None
    return date.fromisoformat(s)  # YYYY-MM-DD


def main():
    p = argparse.ArgumentParser(prog="expense", description="Personal Expense Tracker")
    sub = p.add_subparsers(dest="cmd")

    # add command
    pa = sub.add_parser("add")
    pa.add_argument("amount", type=float)
    pa.add_argument("category")
    pa.add_argument("--date", dest="when")
    pa.add_argument("--note")

    # list command
    pl = sub.add_parser("list")
    pl.add_argument("--start")
    pl.add_argument("--end")

    # summary command
    ps = sub.add_parser("summary")
    ps.add_argument("--start")
    ps.add_argument("--end")

    # archive command
    sub.add_parser("archive")

    # update command
    pu = sub.add_parser("update")
    pu.add_argument("lookup_category")
    pu.add_argument("lookup_date")
    pu.add_argument("amount", type=float)
    pu.add_argument("category")
    pu.add_argument("--date", dest="when")
    pu.add_argument("--note")

    # delete command
    pd = sub.add_parser("delete")
    pd.add_argument("category")
    pd.add_argument("date")

    args = p.parse_args()

    if args.cmd == "add":
        exp = add_expense(args.amount, args.category, parse_date(args.when), args.note)
        print(f"Added: {exp}")

    elif args.cmd == "list":
        for i in list_expenses(parse_date(args.start), parse_date(args.end)):
            print(f"{i['when']}  ${i['amount']:.2f}  {i['category']}  {i['note'] or ''}")

    elif args.cmd == "summary":
        s , t = summary_by_category(parse_date(args.start), parse_date(args.end))
        
        for key, value in s.items():
            print(f"{key}: {value}")
        print (f"Total expense is : {t}")
        
    elif args.cmd == "archive":
        archive_expenses()

    elif args.cmd == "update":
        exp = update_expense_logic(args.lookup_category, parse_date(args.lookup_date), args.amount, args.category, parse_date(args.when), args.note)
        print(f"Updated: {exp}")

    elif args.cmd == "delete":
        result = delete_expense_logic(args.category, parse_date(args.date))
        print(result)

    else:
        p.print_help()


if __name__ == "__main__":
    main()
