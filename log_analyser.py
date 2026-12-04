import re
import os



def open_log(log_file):
    """Opens the specified log file and returns its lines."""
    try:

        with open(log_file, "r") as file:

            log_line = file.readlines()

        return log_line

    except Exception as error:
        print(f"Error: {error}")


def check_log(path):
    """Analyget the log file for failed login attempts using Regex."""

    #improved regex pattern
    pattern = r"(\w{3}\s+\d{2}\s\d{2}:\d{2}:\d{2}).*?from\s(\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b).*?port\s(\d{1,5}\b)"
    lines = open_log(path)

    if lines:
        for line in lines:
            if "Failed" in line:
                try:
                    analysis = re.search(pattern, line)
                
                    if analysis:
                        text = (f"date: {analysis.group(1)}, risky ip:{analysis.group(2)} and port:{analysis.group(3)}\n")
                        write_report_file(text)
                    else:
                        continue
        
                except Exception as error:
                    print(f"Error: {error}")


def write_report_file(text):
    """Appends the analysis result to a report file on the Desktop in every system."""

    home_directory = os.path.expanduser("~")
    desktop_directory = os.path.join(home_directory, "Desktop")
    report_path = os.path.join(desktop_directory, "report_log.txt")

    try:
        with open(report_path, "a")as file:
            file.write(text)

    except Exception as error:
        print(f"Error:{error}")


if __name__ == "__main__":
    print("--- SSH Brute-Force Detection Tool ---")
    address = input(r"please enter your logfile address(default:/var/log/auth.log press enter):")

    target_path = address if address else "/var/log/auth.log"
    print(f"[*] Analyzing: {target_path}\n")
    check_log(target_path)
    print("[+] Analysis complete. Check your Desktop for 'security_report.txt'")