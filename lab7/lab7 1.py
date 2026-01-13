class Employee:
    def __init__(self, name, emp_id):
        self.name = name
        self.id = emp_id

    def get_info(self):
        return f"Сотрудник: {self.name}, ID: {self.id}"


class Manager(Employee):
    def __init__(self, name, emp_id, department):
        Employee.__init__(self, name, emp_id)
        self.department = department

    def manage_project(self, project_name):
        return f"{self.name} управляет проектом «{project_name}» (отдел: {self.department})"

    def get_info(self):
        return f"{Employee.get_info(self)}, Роль: Manager, Отдел: {self.department}"


class Technician(Employee):
    def __init__(self, name, emp_id, specialization):
        Employee.__init__(self, name, emp_id)
        self.specialization = specialization

    def perform_maintenance(self, system_name):
        return f"{self.name} выполняет обслуживание системы «{system_name}» (спец.: {self.specialization})"

    def get_info(self):
        return f"{Employee.get_info(self)}, Роль: Technician, Специализация: {self.specialization}"


class TechManager(Manager, Technician):
    def __init__(self, name, emp_id, department, specialization):
        Employee.__init__(self, name, emp_id)
        self.department = department
        self.specialization = specialization
        self.__team = []

    def add_employee(self, employee):
        if employee is self:
            raise ValueError("Нельзя добавить самого себя в подчинённые")
        if employee in self.__team:
            return
        self.__team.append(employee)

    def get_team_info(self):
        if not self.__team:
            return f"У TechManager {self.name} нет подчинённых."
        result = f"Подчинённые TechManager {self.name}:\n"
        for i, emp in enumerate(self.__team, start=1):
            result += f"{i}. {emp.get_info()}\n"
        return result.rstrip()

    def get_info(self):
        return (
            f"{Employee.get_info(self)}, Роль: TechManager, "
            f"Отдел: {self.department}, Специализация: {self.specialization}, "
            f"Количество подчинённых: {len(self.__team)}"
        )


def demo():
    emp = Employee("Григорий Бабушкин", 101)
    mgr = Manager("Влад Семенов", 201, "Отдел разработки")
    tech = Technician("Дмитрий Марков", 301, "Сети")
    tech_mgr = TechManager("Чекин Роман", 401, "ИТ-отдел", "DevOps")

    tech_mgr.add_employee(emp)
    tech_mgr.add_employee(mgr)
    tech_mgr.add_employee(tech)

    print(emp.get_info())
    print(mgr.get_info())
    print(tech.get_info())
    print(tech_mgr.get_info())
    print()

    print(mgr.manage_project("Внедрение CRM"))
    print(tech.perform_maintenance("Сервер"))
    print(tech_mgr.manage_project("Миграция в облако"))
    print(tech_mgr.perform_maintenance("CI/CD пайплайн"))
    print()

    print(tech_mgr.get_team_info())


if __name__ == "__main__":
    demo()
