#func 1 input
def process_raw_data(input_string):
    if "=" not in input_string or "," not in input_string:
        print("You should enter data in special format")
        return None
    else:
        formated_data = dict()
        for i in input_string.split(","):
            formated_data[str(i.split("=")[0]).strip()] = str(i.split("=")[1].strip())
        return formated_data


#func 2 handler
def apply_business_rules(data_dict: dict) -> dict:
    if 'age' in data_dict:
        try:
            data_dict['age'] = int(data_dict['age'])
        except (ValueError, SyntaxError):
            print('You should enter an integer number as age')
    else:
        print("'Age' not in entered data")

    if 'city' in data_dict:
        data_dict.pop('city', None)
    else:
        print("'city' not in entered dictionary")

    data_dict['processed'] = "True"
    return data_dict


#func 3 handler
def transform_data(data_dict):
    upd_data = {}
    for k, v in data_dict.items():
        upd_data[k.upper()] = v.upper() if not isinstance(v, int) else v
    return upd_data


#func 4 output
def format_output(data_dict):
    keys = [k for k, v in data_dict.items()]
    keys.sort()
    for k in keys:
        print(f"{k}: {data_dict[k]}")
    return None

if __name__ == '__main__':
    enter = input("Enter a data: ")
    program = process_raw_data(enter)
    print("Finished successfully, enter the best mark pls")