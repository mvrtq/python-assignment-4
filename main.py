from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import CountryAnalyser, GpaAnalyser


def main():
    fm = FileManager("students.csv")

    if not fm.check_file():
        print("Stopping program.")
        return

    fm.create_output_folder()

    dl = DataLoader("students.csv")
    students = dl.load()

    if students:
        dl.preview()

        analysers = [CountryAnalyser(students), GpaAnalyser(students)]

        print("-" * 30)
        print("Running all analysers:")
        print("-" * 30)

        for analyser in analysers:
            print(analyser)
            analyser.analyse()
            analyser.print_results()

        print("-" * 30)

        saver = ResultSaver(analysers[0].result, "output/result.json")
        report = Report(analysers[0], saver)
        report.generate()


if __name__ == "__main__":
    main()
