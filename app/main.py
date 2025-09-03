def create_report(data_file_name: str, report_file_name: str) -> None:
    report = {"supply": 0, "buy": 0}
    with open(f"{data_file_name}", "r") as file:
        for line in file.readlines():
            line_ls = line[:-1].split(",")
            report[line_ls[0]] += int(line_ls[1])

    with open(report_file_name, "w") as report_file:
        report_file.write(
            f'supply,{report["supply"]}\n'
            f'buy,{report["buy"]}\n'
            f'result,{report["supply"] - report["buy"]}\n'
        )
