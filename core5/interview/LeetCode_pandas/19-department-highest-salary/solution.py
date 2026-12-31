"""LeetCode 184: Department Highest Salary"""
import pandas as pd


def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    employee["sal_rank"] = employee.groupby("departmentId")["salary"].rank(
        ascending=False,
        method="min",
    )

    employee_dept = pd.merge(
        employee, department,
        left_on="departmentId",
        right_on="id",
        how="left",
    )

    employee_dept_filtered = employee_dept[employee_dept["sal_rank"] == 1]
    employee_dept_filtered = employee_dept_filtered.rename(columns={
        "name_y": "Department",
        "name_x": "Employee",
        "salary": "Salary",
    })
    return employee_dept_filtered[["Department", "Employee", "Salary"]]


def department_highest_salary_max(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:
    """Second way: find the maximum per department, then merge it back."""
    results = employee.groupby("departmentId")["salary"].max()
    results = results.reset_index(name="max_salary")

    output = employee.merge(
        results,
        left_on=["departmentId", "salary"],
        right_on=["departmentId", "max_salary"],
        how="inner",
    )
    output = output.merge(department, left_on="departmentId", right_on="id", how="inner")

    output = output[["name_y", "name_x", "salary"]]
    return output.rename(columns={
        "name_y": "Department",
        "name_x": "Employee",
        "salary": "Salary",
    })


if __name__ == "__main__":
    employee = pd.DataFrame({
        "id": [1, 2, 3, 4, 5],
        "name": ["Joe", "Jim", "Henry", "Sam", "Max"],
        "salary": [70000, 90000, 80000, 60000, 90000],
        "departmentId": [1, 1, 2, 2, 1],
    })
    department = pd.DataFrame({"id": [1, 2], "name": ["IT", "Sales"]})
    print(department_highest_salary(employee, department))
