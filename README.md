# Task Matrix API

A RESTful backend API built with Python and Django designed to manage tasks and automatically prioritize them based on the Eisenhower Matrix framework (Urgent vs. Important).

---

## 🚀 Features

* **Eisenhower Prioritization:** Categorizes tasks into four quadrants:
  1. *Do First* (Urgent & Important)
  2. *Schedule* (Not Urgent & Important)
  3. *Delegate* (Urgent & Not Important)
  4. *Eliminate* (Not Urgent & Not Important)
* **Task Management:** Full CRUD (Create, Read, Update, Delete) capabilities for tasks.
* **Modular Architecture:** Organized into distinct Django apps (`core` for setup/settings, `tasks` for business logic).
* **Filtering & Querying:** Easily filter tasks by matrix quadrant, completion status, or due date.

---

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **Framework:** Django / Django REST Framework
* **Database:** SQLite (Development) / PostgreSQL (Production)

---

## ⚙️ Getting Started

### 1. Prerequisites

Ensure you have Python 3.8+ and `pip` installed on your machine.

### 2. Installation

Clone the repository and navigate into the project directory:

```bash
git clone [https://github.com/Arivuthendral07/task-matrix-api.git](https://github.com/Arivuthendral07/task-matrix-api.git)
cd task-matrix-api
