# log_parser.py

def analyze_logs(log_file_path):
    failed_login_count = 0
    sql_injection_alerts = 0
    
    print(f"[*] Starting log analysis on: {log_file_path}\n")
    
    with open(log_file_path, 'r') as file:
        for line in file:
            # Detect Brute Force / Failed Logins
            if "401" in line or "Invalid password" in line:
                failed_login_count += 1
                print(f"[ALERT] Suspected failed login attempt detected: {line.strip()}")
            
            # Detect SQL Injection Attempt
            if "SELECT" in line or "UNION" in line:
                sql_injection_alerts += 1
                print(f"[CRITICAL] Suspected SQL Injection attempt: {line.strip()}")
                
    # Print Security Metrics Summary
    print("\n" + "="*30)
    print("      SECURITY REPORT SUMMARY      ")
    print("="*30)
    print(f"Total Failed Logins Detected: {failed_login_count}")
    print(f"Total SQL Injection Alerts:  {sql_injection_alerts}")
    print("="*30)

if __name__ == "__main__":
    analyze_logs("mock_access_log.txt")