from file_handler import FileHandler
from manager import Manager
from report_generator import ReportGenerator

def main():
    fh = FileHandler()

    employees = fh.read_csv("employees.csv")
    bonus_data = fh.read_json("bonus.json")

    processed = []

    for emp in employees:
        try:
            emp_id = emp["id"]
            name = emp["name"]
            salary = int(emp["salary"])
            bonus = bonus_data.get(emp_id, 0)

            manager = Manager(emp_id, name, salary, bonus)
            total_salary = manager.calculate_salary()

            status = "High Income" if total_salary > 50000 else "Normal"

            processed.append({
                "id": emp_id,
                "name": name,
                "salary": total_salary,
                "status": status
            })

        except (ValueError, KeyError):
            print(f"Error processing employee: {emp}")

    rg = ReportGenerator()
    report = rg.generate_summary(processed)
    rg.save_output("report.txt", report)

    print("Report generated successfully!")

if __name__ == "__main__":
    main()