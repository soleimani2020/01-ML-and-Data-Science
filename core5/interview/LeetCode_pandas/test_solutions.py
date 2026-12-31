"""Checks every solution against its example."""
import importlib.util
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parent


def load(folder):
    spec = importlib.util.spec_from_file_location(folder, ROOT / folder / "solution.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def assert_same(result, expected):
    pd.testing.assert_frame_equal(
        result.reset_index(drop=True), expected, check_dtype=False, check_column_type=False
    )


def test_combine_two_tables():
    person = pd.DataFrame({
        "personId": [1, 2],
        "lastName": ["Wang", "Alice"],
        "firstName": ["Allen", "Bob"],
    })
    address = pd.DataFrame({
        "addressId": [1, 2],
        "personId": [2, 3],
        "city": ["New York City", "Leetcode"],
        "state": ["New York", "California"],
    })
    expected = pd.DataFrame({"firstName": ["Allen", "Bob"], "lastName": ["Wang", "Alice"], "city": [None, "New York City"], "state": [None, "New York"]})
    assert_same(load("01-combine-two-tables").combine_two_tables(person, address), expected)


def test_order_scores():
    scores = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "score": [3.65, 4.00, 3.85, 4.00],
    })
    expected = pd.DataFrame({"score": [4.00, 4.00, 3.85, 3.65], "rank": [1, 1, 2, 3]})
    assert_same(load("02-rank-scores").order_scores(scores), expected)


def test_find_employees():
    employee = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "name": ["Joe", "Henry", "Sam", "Max"],
        "salary": [70000, 80000, 60000, 90000],
        "managerId": [3, 4, None, None],
    })
    expected = pd.DataFrame({"Employee": ["Joe"]})
    assert_same(load("03-employees-earning-more-than-managers").find_employees(employee), expected)


def test_duplicate_emails():
    person = pd.DataFrame({
        "id": [1, 2, 3, 4, 5, 6],
        "email": ["a@b.com", "c@d.com", "a@b.com", "d@e.com", "c@d.com", "f@g.com"],
    })
    expected = pd.DataFrame({"Email": ["a@b.com", "c@d.com"]})
    assert_same(load("04-duplicate-emails").duplicate_emails(person), expected)


def test_find_customers():
    customers = pd.DataFrame({
        "id": [1, 2, 3, 4],
        "name": ["Joe", "Henry", "Sam", "Max"],
    })
    orders = pd.DataFrame({
        "id": [1, 2],
        "customerId": [3, 1],
    })
    expected = pd.DataFrame({"Customers": ["Henry", "Max"]})
    assert_same(load("05-customers-who-never-order").find_customers(customers, orders), expected)


def test_delete_duplicate_emails():
    person = pd.DataFrame({
        "id": [3, 1, 2],
        "email": ["john@example.com", "john@example.com", "bob@example.com"],
    })
    expected = pd.DataFrame({"id": [1, 2], "email": ["john@example.com", "bob@example.com"]})
    result = load("06-delete-duplicate-emails").delete_duplicate_emails(person)
    assert result is None
    assert_same(person, expected)


def test_game_analysis():
    activity = pd.DataFrame({
        "player_id": [1, 1, 2, 3, 3],
        "event_date": ["2016-03-01", "2016-05-02", "2017-06-25", "2016-03-02", "2018-07-03"],
    })
    expected = pd.DataFrame({
        "player_id": [1, 2, 3],
        "first_login": ["2016-03-01", "2017-06-25", "2016-03-02"],
    })
    solution = load("07-game-play-analysis-1")
    assert_same(solution.game_analysis(activity), expected)
    assert_same(solution.game_analysis_transform(activity), expected)
    assert activity.shape == (5, 2)


def test_employee_bonus():
    employee = pd.DataFrame({
        "empId": [3, 1, 2, 4],
        "name": ["Brad", "John", "Dan", "Thomas"],
        "supervisor": [None, 3, 3, 3],
        "salary": [4000, 1000, 2000, 4000],
    })
    bonus = pd.DataFrame({"empId": [2, 4], "bonus": [500, 2000]})
    expected = pd.DataFrame({"name": ["Brad", "John", "Dan"], "bonus": [None, None, 500.0]})
    assert_same(load("08-employee-bonus").employee_bonus(employee, bonus), expected)


def test_find_classes():
    courses = pd.DataFrame({
        "student": list("ABCDEFGHI"),
        "class": ["Math", "English", "Math", "Biology", "Math", "Computer", "Math", "Math", "Math"],
    })
    find_classes = load("09-classes-with-at-least-5-students").find_classes
    expected = pd.DataFrame({"class": ["Math"]})
    assert_same(find_classes(courses), expected)
    assert_same(find_classes(courses.iloc[:-1]), expected)  # exactly 5 students


def test_find_customer_referee():
    customer = pd.DataFrame({
        "id": [1, 2, 3, 4, 5, 6],
        "name": ["Will", "Jane", "Alex", "Bill", "Zack", "Mark"],
        "referee_id": [None, None, 2, None, 1, 2],
    })
    find_customer_referee = load("10-find-customer-referee").find_customer_referee
    expected = pd.DataFrame({"name": ["Will", "Jane", "Bill", "Zack"]})
    for dtype in ("float64", "Int64"):  # empty values behave differently
        assert_same(find_customer_referee(customer.astype({"referee_id": dtype})), expected)


def test_largest_orders():
    largest_orders = load("11-customer-with-most-orders").largest_orders
    orders = pd.DataFrame({"order_number": [1, 2, 3, 4], "customer_number": [1, 2, 3, 3]})
    assert_same(largest_orders(orders), pd.DataFrame({"customer_number": [3]}))
    tie = pd.DataFrame({"order_number": [1, 2, 3, 4, 5], "customer_number": [1, 2, 2, 3, 3]})
    assert_same(largest_orders(tie), pd.DataFrame({"customer_number": [2, 3]}))


def test_big_countries():
    world = pd.DataFrame({
        "name": ["Neither", "Only area", "Only population", "Both"],
        "area": [2999999, 3000000, 2999999, 3000000],
        "population": [24999999, 24999999, 25000000, 25000000],
    })
    expected = pd.DataFrame({
        "name": ["Only area", "Only population", "Both"],
        "population": [24999999, 25000000, 25000000],
        "area": [3000000, 2999999, 3000000],
    })
    assert_same(load("12-big-countries").big_countries(world), expected)


def test_sales_person():
    people = pd.DataFrame({
        "sales_id": [1, 2, 3, 4, 5],
        "name": ["John", "Amy", "Mark", "Pam", "Alex"],
    })
    company = pd.DataFrame({"com_id": [1, 2, 3, 4], "name": ["RED", "ORANGE", "YELLOW", "GREEN"]})
    orders = pd.DataFrame({
        "order_id": [1, 2, 3, 4, 5],
        "com_id": [3, 4, 1, 1, 1],
        "sales_id": [4, 5, 1, 4, 4],
    })
    sales_person = load("13-sales-person").sales_person
    assert_same(sales_person(people, company, orders), pd.DataFrame({"name": ["Amy", "Mark", "Alex"]}))
    # nobody sold to RED: everyone stays
    assert_same(sales_person(people, company, orders.iloc[:2]), people[["name"]])


def test_triangle_judgement():
    sides = pd.DataFrame({"x": [13, 10, 1, 5], "y": [15, 20, 2, 1], "z": [30, 15, 3, 1]})
    expected = sides.assign(triangle=["No", "Yes", "No", "No"])  # 1 + 2 = 3 is not a triangle
    assert_same(load("14-triangle-judgement").triangle_judgement(sides.copy()), expected)


def test_biggest_single_number():
    biggest_single_number = load("15-biggest-single-number").biggest_single_number
    numbers = pd.DataFrame({"num": [8, 8, 3, 3, 1, 4, 5, 6]})
    assert_same(biggest_single_number(numbers), pd.DataFrame({"num": [6]}))
    no_single = biggest_single_number(pd.DataFrame({"num": [8, 8, 7, 7, 3, 3, 3]}))
    assert no_single.shape == (1, 1)
    assert no_single["num"].isna().all()


def test_not_boring_movies():
    cinema = pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "movie": ["War", "Science", "Irish", "Ice song", "House card"],
        "description": ["great 3D", "fiction", "boring", "fantasy", "interesting"],
        "rating": [8.9, 8.5, 6.2, 8.6, 9.1],
    })
    expected = pd.DataFrame({
        "id": [5, 1],
        "movie": ["House card", "War"],
        "description": ["interesting", "great 3D"],
        "rating": [9.1, 8.9],
    })
    assert_same(load("16-not-boring-movies").not_boring_movies(cinema), expected)


def test_second_highest_salary():
    second_highest_salary = load("17-second-highest-salary").second_highest_salary
    employee = pd.DataFrame({"id": [1, 2, 3, 4], "salary": [100, 300, 200, 300]})
    assert_same(second_highest_salary(employee), pd.DataFrame({"SecondHighestSalary": [200]}))
    for salaries in ([100], [100, 100]):  # no second salary
        result = second_highest_salary(pd.DataFrame({"id": range(len(salaries)), "salary": salaries}))
        assert result.shape == (1, 1)
        assert result["SecondHighestSalary"].isna().all()


def test_consecutive_numbers():
    consecutive_numbers = load("18-consecutive-numbers").consecutive_numbers
    for numbers, expected in (
        ([1, 1, 1, 1, 2, 1, 2], [1]),
        ([1, 1, 1, 2, 2, 2], [1, 2]),
        ([1, 1, 2, 1], []),
    ):
        logs = pd.DataFrame({"id": range(1, len(numbers) + 1), "num": numbers})
        assert consecutive_numbers(logs)["ConsecutiveNums"].tolist() == expected


def test_department_highest_salary():
    # Henry earns the maximum of IT, but he works in Sales
    employee = pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "name": ["Joe", "Jim", "Henry", "Sam", "Max"],
        "salary": [70000, 90000, 90000, 100000, 90000],
        "departmentId": [1, 1, 2, 2, 1],
    })
    department = pd.DataFrame({"id": [1, 2], "name": ["IT", "Sales"]})
    solution = load("19-department-highest-salary")
    for function in (solution.department_highest_salary, solution.department_highest_salary_max):
        result = function(employee.copy(), department)
        assert list(result.columns) == ["Department", "Employee", "Salary"]
        assert sorted(result.values.tolist()) == [
            ["IT", "Jim", 90000], ["IT", "Max", 90000], ["Sales", "Sam", 100000]
        ]


def test_find_managers():
    employee = pd.DataFrame({
        "id": [101, 102, 103, 104, 105, 106, 107],
        "name": ["John", "Dan", "James", "Amy", "Anne", "Ron", "Tom"],
        "department": ["A", "A", "A", "A", "A", "B", "B"],
        "managerId": [None, 101, 101, 101, 101, 101, 102],
    })
    find_managers = load("20-managers-with-5-direct-reports").find_managers
    assert find_managers(employee)["name"].tolist() == ["John"]
    # John has only four people left
    assert find_managers(employee.drop(index=5))["name"].tolist() == []
