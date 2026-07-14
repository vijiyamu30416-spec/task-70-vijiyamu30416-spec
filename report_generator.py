class ReportGenerator:

    def generate_summary(self, employees):
        report = []
        for emp in employees:
            report.append(
                f"{emp['id']} | {emp['name']} | {emp['salary']} | {emp['status']}"
            )
        return report

    def save_output(self, filename, report):
        with open(filename, "w") as file:
            for line in report:
                file.write(line + "\n")