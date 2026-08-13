from abc import ABC, abstractmethod

# Base class for all employees
class Employee(ABC):
    def __init__(self, name: str, emp_id: int, salary: float):
        self._name = name           # Protected attribute
        self._id = emp_id           # Protected attribute
        self._salary = salary       # Protected attribute

    @property
    def name(self) -> str:         # Public getter
        return self._name

    @abstractmethod
    def calculate_bonus(self) -> float:
        pass  # Abstract method to be implemented by subclasses

# Subclass for Manager
class Manager(Employee):
    def __init__(self, name: str, emp_id: int, salary: float, bonus_rate: float):
        super().__init__(name, emp_id, salary)
        self.__bonus_rate = bonus_rate  # Private attribute specific to Manager

    def calculate_bonus(self) -> float:
        return self._salary * self.__bonus_rate  # Bonus logic for Manager

# Interface for task assignment
class TaskAssignable(ABC):
    @abstractmethod
    def assign_task(self, task: str) -> None:
        pass  # Abstract method

# Subclass for Developer
class Developer(Employee, TaskAssignable):
    def __init__(self, name: str, emp_id: int, salary: float, programming_language: str):
        super().__init__(name, emp_id, salary)
        self.__programming_language = programming_language  # Private attribute

    def calculate_bonus(self) -> float:
        return self._salary * 0.10  # Different bonus logic for Developer

    def assign_task(self, task: str) -> None:
        print(f"{self._name} is assigned to: {task}")

# Separate class for Team
class Team:
    def __init__(self, team_name: str):
        self.__team_name = team_name  # Private attribute
        self.__members = []          # Composition: Team has members

    def add_member(self, employee: Employee) -> None:
        self.__members.append(employee)

    def display_team(self) -> None:
        print(f"Team: {self.__team_name}")
        for member in self.__members:
            print(f"- {member.name}")

# Demonstration
if __name__ == "__main__":
    manager = Manager("Alice", 101, 100000, 0.15)
    developer = Developer("Bob", 102, 80000, "Python")

    team = Team("Project A")
    team.add_member(manager)
    team.add_member(developer)

    team.display_team()

    print(f"{manager.name}'s bonus: {manager.calculate_bonus()}")
    print(f"{developer.name}'s bonus: {developer.calculate_bonus()}")

    developer.assign_task("Implement feature X")