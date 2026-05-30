def find_call_log(call_log,phone_number):
    found_entries=set()
    for entry in call_log:
        if call_log[entry]==phone_number:
            found_entries.add(entry)
        return found_entries
#example call log dictionary
call_log={
    'John Doe':'123-456-7890',
    'Jane Smith':'987-654-3210',
    'Alice Johnson':'555-123-4567',
    'Bob Brown':'123-456-7890',
    'Charlie Davis':'555-123-4567'
    }
#Example phone number to search for
phone_number='123-456-7890'
#Find the call log entries for the given phone number
found_entries=find_call_log(call_log,phone_number)
#Print the found entries
if found_entries:
    print(f"Call log entries for phone number{phone_number}:")
    for entry in found_entries:
        print(entry)
else:
    print(f"No call log entries found for phone number{phone_number}")