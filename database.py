import re
import sys

# Main logic of this code is checking if given command starts with one of the commands  we built, for ex: INSERT
# tables[table_name]["titles"] stores our titles
# tables[table_name]["habit"] stores our 'key:value' pairs, in other words 'data'
# This program checks whether the given table name exists or not
# By running titles = tables[table_name]["titles"] we can observe that ...
# If any error occurs(because of the [table_name] does not exist), program goes to negative function (by except method)
# if table name exist program goes to -> result_<func>_positive function
# if table name does not exist program goes to -> result_<func>_negative function
# This program also checks whether the given column name exists or not
# By running key_index = title.index(key) we can observe that ...
# If any error occurs(because of the title.index(key) does not exist), program prints an error message

def process(commands,tables):
    def print_hashtags():
        print("#######################################################\n")

    def handle_create_table(command,tables):
        try:
            _, table_name, all_titles = command.split()  # split by spaces
            all_titles = all_titles.split(',')  # split by commas
            tables[table_name] = {"titles": all_titles, "habit": []}  # we will append dictionaries of key:values
            print_table_create(table_name, tables)  # prints the name and titles of created table
        except ValueError:  # for incorrect command formats
            pass

    def print_table_create(table_name, tables):
        print("###################### CREATE #########################")
        print(f"Table '{table_name}' created with columns: {tables[table_name]['titles']}")
        print_hashtags()

    def handle_insert(command,tables):
        try:
            _, table_name, values = command.split(" ", 2) # split by first and second spaces
            values = values.split(',')
            try:
                row = dict(zip(tables[table_name]["titles"], values))  # zipping key:value pairs, dict format
                tables[table_name]["habit"].append(row)  # habits will help us with many things
                print_table_insert(table_name, row, tables)  # prints inserted datas and table name
            except:
                print("###################### INSERT #########################")
                print(f"Table {table_name} not found")
                print(f"Inserted into '{table_name}': {tuple(values)}")
                print_hashtags()
        except (ValueError, KeyError, IndexError):  # for incorrect command formats
            pass

    def print_table_insert(table_name, row, tables):
        print("###################### INSERT #########################")
        print(f"Inserted into '{table_name}': {tuple(row.values())}")
        print()
        print(f"Table: {table_name}")
        draw_with_lines(tables, table_name)
        print_hashtags()

    def draw_with_lines(tables, table_name):
        # Main function of drawing visual table

        data = tables[table_name]["habit"]
        titles = tables[table_name]["titles"]

        max_width = {title: len(title) for title in titles}
        # simple loop for finding max width of each column
        for row in data:
            for key, value in row.items():
                max_width[key] = max(max_width[key], len(str(value)))

        # draws horizontal line
        def draw_line():
            print("+", end="")
            for title in titles:
                print("-" * (max_width[title] + 2), end="+")
            print()

        # prints titles
        draw_line()
        print("|", end="")
        for title in titles:
            print(f" {title.ljust(max_width[title])} ", end="|")  # prints titles
        print()
        draw_line()

        # prints habit
        for row in data:
            print("|", end="")
            for title in titles:
                print(f" {str(row.get(title, '')).ljust(max_width[title])} ", end="|")
            print()
        draw_line()

    def handle_select(command,tables):
        try:
            _, table_name, others = command.split(" ", 2) # split by first and second spaces
            titles, where, conditions = others.split(" ", 2)  # split for checking titles and conditions
            titles = list(titles.split(','))

            conditions = conditions.strip("{}").replace('"', '').split(',') # cleaning key-value pairs
            condition_dict = {} # stores our condition key-value pairs for multiple conditions
            for condition in conditions:
                key, value = map(str.strip, condition.split(':'))
                condition_dict[key] = value

            try:
                result_select_positive(table_name, tables, titles, condition_dict)
            except (ValueError, KeyError, IndexError):
                result_select_negative(table_name, tables, titles, condition_dict)
        except ValueError:  # for incorrect command formats
            pass

    def result_select_positive(table_name, tables, titles, conditions):
        titles2 = tables[table_name]["titles"] # checking for table existence
        print("###################### SELECT #########################")

        if titles == ["*"]: # part for selecting all
            for key in tables[table_name]["titles"]: # checking for column existence
                try:
                    key_index = titles2.index(key)
                except:
                    print(f"Column {key} does not exist")
                    print(f"Condition: {conditions}")
                    print(f"Select result from '{table_name}': None")
                    print_hashtags()
                    return

            positive_condition = [] # stores matching conditions
            found_match = False # if conditions does not match, program goes to 'None' part

            for row in tables[table_name]["habit"]:
                # selects matched values
                if all(row.get(key) == value for key, value in conditions.items()):
                    found_match = True
                    true_row = tuple(row[title] for title in tables[table_name]["titles"])
                    positive_condition.append(true_row)

            positive_condition.sort()

            print(f"Condition: {conditions}")
            if not found_match:
                print(f"Select result from '{table_name}': None")
            else:
                print(f"Select result from '{table_name}': {positive_condition}")

            print_hashtags()
            return

        for title in titles:
            try:
                key_index = titles2.index(title) # checking for column existence
            except:
                print(f"Column {title} does not exist")
                print(f"Condition: {conditions}")
                print(f"Select result from '{table_name}': None")
                print_hashtags()
                return

        for key in conditions.keys():
            try:
                key_index = titles2.index(key) # checking for column existence
            except:
                print(f"Column {key} does not exist")
                print(f"Condition: {conditions}")
                print(f"Select result from '{table_name}': None")
                print_hashtags()
                return

        positive_condition = [] # stores matching conditions
        found_match = False # if conditions does not match, program goes to 'None' part

        for row in tables[table_name]["habit"]:
            if all(row.get(key) == value for key, value in conditions.items()): # selects matched values
                found_match = True
                true_row = tuple(row[title] for title in titles)
                positive_condition.append(true_row)

        positive_condition.sort()

        print(f"Condition: {conditions}")
        if not found_match:
            print(f"Select result from '{table_name}': None")
        else:
            print(f"Select result from '{table_name}': {positive_condition}")
        print_hashtags()

    def result_select_negative(table_name, tables, titles, conditions):
        print("###################### SELECT #########################")
        print(f"Table {table_name} not found")
        print(f"Condition: {conditions}")
        print(f"Select result from '{table_name}': None")
        print_hashtags()

    def handle_delete(command,tables):
        try:
            _, table_name, where, wanted = command.split(" ", 3)
            wanted = str(wanted).strip("{}").replace('"', '')

            deleting_dict = {} # stores our key-value pairs for multiple conditions
            for deletes in wanted.split(','):
                if ':' in deletes:
                    key, value = map(str.strip, deletes.split(':'))
                    if value.isdigit(): # part for printing without apostrophe
                        value = int(value)
                    deleting_dict[key] = value
                else:
                    pass

            try:
                result_delete_positive(table_name, tables, deleting_dict)
            except (ValueError, KeyError, IndexError):
                result_delete_negative(table_name, tables, deleting_dict)
        except ValueError: # possible part of deleting all table
            try:
                _ ,table_name = command.split()
                deleting_dict = None

                try:
                    result_delete_positive(table_name, tables, deleting_dict)
                except (ValueError, KeyError, IndexError):
                    result_delete_negative(table_name, tables, deleting_dict)
            except:
                pass

    def result_delete_positive(table_name, tables, deleting_dict):
        titles = tables[table_name]["titles"] # checking for table existence

        row_to_delete = []
        all_delete_row = len(tables[table_name]["habit"])

        if deleting_dict is None: # part for deleting all table
            row_to_delete = tables[table_name]["habit"] # all rows will be deleted
        else:
            for key, value in deleting_dict.items():
                try:
                    key_index = titles.index(key) # checking for column existence
                except:
                    print("###################### DELETE #########################")
                    print(f"Deleted from '{table_name}' where {deleting_dict}")
                    print(f"Column {key} does not exist")
                    print(f"{len(row_to_delete)} rows deleted.")
                    print()
                    print(f"Table: {table_name}")
                    draw_with_lines(tables, table_name) # draw table
                    print_hashtags()
                    return

            for row in tables[table_name]["habit"]:
                if all(str(row.get(key)) == str(value) for key, value in deleting_dict.items()):
                    row_to_delete.append(row)

        new_habit = [] # stores the parts that will not be deleted
        for row in tables[table_name]["habit"]:
            if row not in row_to_delete:
                new_habit.append(row)

        tables[table_name]["habit"] = new_habit

        if deleting_dict is None:
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where *")
            print(f"{all_delete_row} rows deleted")
            print()
            print(f"Table: {table_name}")
            draw_with_lines(tables, table_name) # draw table
            print_hashtags()
        else:
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where {deleting_dict}")
            print(f"{len(row_to_delete)} rows deleted.")
            print()
            print(f"Table: {table_name}")
            draw_with_lines(tables, table_name) # draw table
            print_hashtags()

    def result_delete_negative(table_name, tables, deleting_dict):
        print("###################### DELETE #########################")
        print(f"Deleted from '{table_name}' where {deleting_dict}")
        print(f"Table {table_name} not found")
        print("0 rows deleted.")
        print_hashtags()

    def handle_count(command,tables):
        try:
            _, table_name, where, wanted = command.split(" ", 3)
            wanted = wanted.strip("{}").replace('"', '').split(',')
            count_dict = {}
            if wanted == ["*"]: # part for counting all
                count_dict = {"*":"*"}
            else:
                for counts in wanted:
                    key, value = map(str.strip, counts.split(':'))
                    count_dict[key] = value

            try:
                result_count_positive(table_name, tables, count_dict)
            except (ValueError, KeyError, IndexError):
                result_count_negative(table_name)
        except (ValueError, KeyError, IndexError):
            pass

    def result_count_positive(table_name, tables, count_dict):
        titles = tables[table_name]["titles"] # check for table existence

        all_count = len(tables[table_name]["habit"]) # for counting all
        counter_set = set()

        if count_dict.keys() == {"*"}: # part for counting all
            print("###################### COUNT #########################")
            print(f"Count: {all_count}")
            print(f"Total number of entries in '{table_name}' is {all_count}")
            print_hashtags()
        else:
            for key, value in count_dict.items():
                try:
                    key_index = titles.index(key) # checking for column existence
                except:
                    print("###################### COUNT #########################")
                    print(f"Column {key} does not exist")
                    print(f"Total number of entries in '{table_name}' is {len(list(counter_set))}")
                    print_hashtags()
                    return

            for row in tables[table_name]["habit"]: # func to total number of counts
                if all(str(row.get(key)) == str(value) for key, value in count_dict.items()):
                    counter_set.add(tuple(row.items()))

            print("###################### COUNT #########################")
            print(f"Count: {len(counter_set)}")
            print(f"Total number of entries in '{table_name}' is {len(counter_set)}")
            print_hashtags()

    def result_count_negative(table_name):
        print("###################### COUNT #########################")
        print(f"Table {table_name} not found")
        print(f"Total number of entries in '{table_name}' is 0")
        print_hashtags()

    def handle_update(command,tables):
        try:
            part1, wanted = command.split(" WHERE ") # split by WHERE into two parts
            _, table_name, changing = part1.split(" ", 2)
            wanted = wanted.strip("{}").replace('"', '') # make condition clean
            key2, value2 = map(str.strip, wanted.split(':'))
            # key2 and value2 is the pairs of conditional part
            changing = changing.strip("{}").replace('"', '')

            changing_dict = {} # stores key value pairs for multiple conditions

            for changes in changing.split(','):
                key, value = map(str.strip, changes.split(':'))
                changing_dict[key] = value

            try:
                result_update_positive(table_name, tables, changing_dict, key2, value2)
            except:
                result_update_negative(table_name, changing_dict, key2, value2)
        except:
            pass

    def result_update_positive(table_name, tables, changing_dict, key2, value2):
        titles = tables[table_name]["titles"] # checking for table existence

        print("###################### UPDATE #########################")
        print(f"Updated '{table_name}' with {changing_dict} where {{'{key2}': '{value2}'}}")

        for key in changing_dict.keys():
            try:
                key_index = titles.index(key) # checking for column existence
            except:
                print(f"Column {key} does not exist")
                print("0 rows updated.")
                print()
                print(f"Table: {table_name}")
                draw_with_lines(tables, table_name)
                print_hashtags()
                return

        try:
            key2_index = titles.index(key2)
        except:
            print(f"Column {key2} does not exist") # checking column existence
            print("0 rows updated.")
            print()
            print(f"Table: {table_name}")
            draw_with_lines(tables, table_name)
            print_hashtags()
            return

        counter = 0 # counts the total number of updates
        for row in tables[table_name]["habit"]:
            if str(row.get(key2)) == str(value2):
                for key, value in changing_dict.items():
                    row[key] = value # updates the value
                counter += 1

        print(f"{counter} rows updated.")
        print()
        print(f"Table: {table_name}")
        draw_with_lines(tables, table_name)
        print_hashtags()

    def result_update_negative(table_name, changing_dict, key2, value2):
        print("###################### UPDATE #########################")
        print(f"Updated '{table_name}' with {changing_dict} where {{'{key2}': '{value2}'}}")
        print(f"Table {table_name} not found"),
        print("0 rows updated.")
        print_hashtags()

    def handle_join(command,tables):
        try: # checking format accuracy
            _, table_names, on, common = command.split(" ", 3) # split by first 3 spaces
            table_names = list(table_names.split(","))
            table1, table2 = table_names[0], table_names[1] # tables to join

            # checking table existences
            if table1 not in tables and table2 not in tables:
                result_join_negative(table1, table2, "both tables")
            elif table1 not in tables:
                result_join_negative(table1, table2, table1)
            elif table2 not in tables:
                result_join_negative(table1, table2, table2)
            else:
                result_join_positive(tables, table1, table2, common)
        except (ValueError, KeyError, IndexError):
            pass

    def result_join_positive(tables, table1, table2, common):
        print("####################### JOIN ##########################")
        print(f"Joın tables {table1} and {table2}")

        # checking whether column exist on both tables or not
        try:
            columns1 = tables[table1]["titles"]
            columns2 = tables[table2]["titles"]

            key_index1 = columns1.index(common) # checking column existence
            key_index2 = columns2.index(common) # checking column existence
        except:
            print(f"Column {common} does not exist")
            print_hashtags()
            return

        joined_table = {"habit": []} # new dictionary for drawing joined table

        # combine based on common column
        for row1 in tables[table1]["habit"]:
            for row2 in tables[table2]["habit"]:
                if row1.get(common) == row2.get(common):
                    combined_row = {**row1, **row2}
                    joined_table["habit"].append(combined_row)

        total_rows = len(joined_table["habit"])
        print(f"Join result ({total_rows} rows):")
        print()
        print("Table: Joined Table")

        draw_join_table(tables, table1, table2, common)
        print_hashtags()

    def draw_join_table(tables, table1, table2, common):
        # definitions
        data1 = tables[table1]["habit"]
        data2 = tables[table2]["habit"]
        title1 = tables[table1]["titles"]
        title2 = tables[table2]["titles"]
        titles = title1 + title2

        # maximum widths of first table
        find_max_width1 = {title: len(title) for title in title1}
        for row in data1:
            for key, value in row.items():
                find_max_width1[key] = max(find_max_width1[key], len(str(value)))

        # maximum widths of second table
        find_max_width2 = {title: len(title) for title in title2}
        for row in data2:
            for key, value in row.items():
                find_max_width2[key] = max(find_max_width2[key], len(str(value)))
        # list of lengths in order
        lengths = list(find_max_width1.values()) + list(find_max_width2.values())

        # prints horizontal line
        def draw_line_j():
            print("+", end="")
            for l in lengths:
                print("-" * (l + 2), end="+")
            print()

        draw_line_j()

        # prints titles
        print("|", end="")
        for i, title in enumerate(titles):
            print(f" {title.ljust(lengths[i])} ", end="|")
        print()

        draw_line_j()

        new_list = [] # stores common data
        for row1 in data1:
            for row2 in data2:
                if row1.get(common) == row2.get(common):
                    new_list.append(list(row1.values()) + list(row2.values()))

        # print habits
        for row in new_list:
            print("|", end="")
            for i, cell in enumerate(row):
                print(f" {str(cell).ljust(lengths[i])} ", end="|")
            print()

        draw_line_j()

    def result_join_negative(table1, table2, name):
        print("####################### JOIN ##########################")
        print(f"Joın tables {table1} and {table2}")
        print(f"Table {name} does not exist")
        print_hashtags()

    def get_command(commands): # loop for getting commands
        for command in commands:
            try:
                if command.startswith('CREATE_TABLE'):
                    handle_create_table(command,tables)
                elif command.startswith('INSERT'):
                    handle_insert(command,tables)
                elif command.startswith('DELETE'):
                    handle_delete(command,tables)
                elif command.startswith('SELECT'):
                    handle_select(command,tables)
                elif command.startswith('UPDATE'):
                    handle_update(command,tables)
                elif command.startswith('COUNT'):
                    handle_count(command,tables)
                elif command.startswith('JOIN'):
                    handle_join(command,tables)
                else:
                    pass
            except:
                print("Error processing command")

    get_command(commands)

def main():
    if len(sys.argv) < 2:
        print("Usage: python script.py <input_file>")
        sys.exit(1)

    input_file = sys.argv[1]

    try:
        with open(input_file, 'r') as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: The file {input_file} does not exist.")

    lines = re.split(r'\n', text)  # Splitting command by '\n' so we can read it by lines
    tables = {}  # The main dictionary for all of this work
    process(lines, tables)

if __name__ == "__main__":
    main()
