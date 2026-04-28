import os
import csv
import json


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        print(f"Error: {self.filename} not found.")
        return False

    def create_output_folder(self):
        if not os.path.exists('output'):
            os.makedirs('output')


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.students.append(row)
            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: The file '{self.filename}' was not found.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        return self.students

    def preview(self, n=5):
        print(f"\nFirst {n} rows:")
        print("-" * 35)
        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")
        print("-" * 35)



class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        try:
            # 1. Filter GPA > 3.8
            high_gpa = list(filter(lambda s: float(s['GPA']) > 3.8, self.students))

            # 2. Map to extract only GPA values
            gpa_values = list(map(lambda s: float(s['GPA']), self.students))

            # 3. Filter hard workers (study_hours_per_day > 4)
            # Note: Ensure your CSV has this column or use a default/try-except
            hard_workers = list(filter(lambda s: float(s.get('study_hours_per_day', 0)) > 4, self.students))

            avg_gpa = round(sum(gpa_values) / len(gpa_values), 2)

            self.result = {
                "total_students": len(self.students),
                "average_gpa": avg_gpa,
                "highest_gpa": max(gpa_values),
                "lowest_gpa": min(gpa_values),
                "students_gpa_gt_3_5": len([g for g in gpa_values if g > 3.5]),
                "count_gpa_gt_3_8": len(high_gpa),
                "hard_workers_count": len(hard_workers)
            }

            print("\nLambda / Map / Filter")
            print("-" * 35)
            print(f"GPA > 3.8 : {len(high_gpa)}")
            print(f"GPA values (first 5) : {gpa_values[:5]}")
            print(f"study_hours_per_day > 4 : {len(hard_workers)}")
            print("-" * 35)

        except ValueError:
            print("Warning: A value could not be converted to float. Skipping row.")

        return self.result

    def print_results(self):
        print("\nGPA Analysis")
        print("-" * 35)
        print(f"Total students : {self.result['total_students']}")
        print(f"Average GPA : {self.result['average_gpa']}")
        print(f"Highest GPA : {self.result['highest_gpa']}")
        print(f"Lowest GPA : {self.result['lowest_gpa']}")
        print(f"Students GPA>3.5 : {self.result['students_gpa_gt_3_5']}")
        print("-" * 35)


#Task 4: ResultSaver
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, 'w', encoding='utf-8') as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving file: {e}")


#Task 5: Main
if __name__ == "__main__":
    target_file = '/Users/olzhasakhonov/Downloads/students.csv'

    fm = FileManager(target_file)
    if not fm.check_file():
        print('Stopping program.')
        exit()

    fm.create_output_folder()

    dl = DataLoader(target_file)
    data = dl.load()
    dl.preview()

    analyser = DataAnalyser(data)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, 'output/result.json')
    saver.save_json()

    # Task A4: Test error handling
    print("\nTesting Error Handling with wrong file:")
    bad_dl = DataLoader("wrong_file.csv")
    bad_dl.load()