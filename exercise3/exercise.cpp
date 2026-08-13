#include <iostream>
#include <vector>
#include <string>
using namespace std;

// Base class for all employees
class Employee {
protected:
    string name;       // Protected visibility for subclasses
    int id;
    double salary;      // Protected field

public:
    Employee(const string& name, int id, double salary) : name(name), id(id), salary(salary) {} // Constructor

    virtual ~Employee() {} // Virtual destructor for polymorphism

    string getName() const { return name; }  // Public getter

    virtual double calculateBonus() const = 0; // Pure virtual method
};

// Subclass for Manager
class Manager : public Employee {
private:
    double bonusRate;  // Specific to Manager

public:
    Manager(const string& name, int id, double salary, double bonusRate)
        : Employee(name, id, salary), bonusRate(bonusRate) {}

    double calculateBonus() const override {
        return salary * bonusRate;  // Implement bonus calculation
    }
};

// Interface for task assignment
class TaskAssignable {
public:
    virtual void assignTask(const string& task) = 0; // Pure virtual method
    virtual ~TaskAssignable() {} // Virtual destructor for polymorphism
};

// Subclass for Developer
class Developer : public Employee, public TaskAssignable {
private:
    string programmingLanguage;  // Specific to Developer

public:
    Developer(const string& name, int id, double salary, const string& programmingLanguage)
        : Employee(name, id, salary), programmingLanguage(programmingLanguage) {}

    double calculateBonus() const override {
        return salary * 0.10;  // Different bonus logic
    }

    void assignTask(const string& task) override {
        cout << name << " is assigned to: " << task << endl;
    }
};

// Separate class for Team
class Team {
private:
    string teamName;
    vector<Employee*> members;   // Composition: Team has members

public:
    Team(const string& teamName) : teamName(teamName) {}

    ~Team() { 
        for (Employee* member : members) delete member; // Clean up dynamically allocated memory
    }

    void addMember(Employee* employee) {
        members.push_back(employee);
    }

    void displayTeam() const {
        cout << "Team: " << teamName << endl;
        for (const Employee* member : members) {
            cout << "- " << member->getName() << endl;
        }
    }
};

// Main function to demonstrate the design
int main() {
    Manager* manager = new Manager("Alice", 101, 100000, 0.15);
    Developer* developer = new Developer("Bob", 102, 80000, "C++");

    Team team("Project A");
    team.addMember(manager);
    team.addMember(developer);

    team.displayTeam();

    cout << manager->getName() << "'s bonus: " << manager->calculateBonus() << endl;
    cout << developer->getName() << "'s bonus: " << developer->calculateBonus() << endl;

    developer->assignTask("Implement feature X");

    // Team destructor will clean up members
    return 0;
}