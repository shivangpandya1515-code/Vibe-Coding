# 🚀 Practical-10: Managing Laravel Project Versions and Updates Using Git and GitHub

<p align="center">

  **Version Control and Project Management Using Git & GitHub**

  ![Git](https://img.shields.io/badge/Git-Version%20Control-F05032?style=for-the-badge&logo=git&logoColor=white)
  ![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github)
  ![Laravel](https://img.shields.io/badge/Laravel-PHP%20Framework-FF2D20?style=for-the-badge&logo=laravel&logoColor=white)
  ![VS Code](https://img.shields.io/badge/VS%20Code-Editor-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

</p>

---

## 📌 Experiment Details

**Experiment Title:** Managing Laravel Project Versions and Updates Using Git and GitHub.

**Objective:** To manage project versions using Git and GitHub by creating commits, maintaining branches, pulling updates, resolving changes, and updating the deployed project.

**Practical Number:** 10

**Subject:** Vibe Coding

---

## 🎯 Aim of the Practical

To understand and implement version control for a Laravel web application using Git and GitHub. This practical demonstrates how to track project changes, maintain different development branches, collaborate through remote repositories, merge updates, and resolve merge conflicts.

## 🛠️ Technologies and Tools Used

| Technology / Tool | Purpose |
|---|---|
| Laravel | PHP web application framework |
| PHP | Backend programming language |
| Git | Distributed version control |
| GitHub | Remote code hosting and collaboration |
| Visual Studio Code | Code editor |
| PowerShell | Command-line interface |
| Git Branches | Managing separate development versions |

---

## 📂 Project Structure

```text
Vibe Coding/
│
├── Practical-1/
├── Practical-2/
├── Practical-3/
├── Practical-4/
├── Practical-7/
├── Practical-8/
├── Practical-9/
│
└── Practical-10/
    │
    ├── README.md
    │
    └── laravel-app/
        ├── app/
        ├── bootstrap/
        ├── config/
        ├── database/
        ├── public/
        ├── resources/
        │   └── views/
        │       └── welcome.blade.php
        ├── routes/
        ├── storage/
        ├── tests/
        ├── artisan
        ├── composer.json
        ├── composer.lock
        └── .gitignore
```

*Note: The `.env` and `vendor/` directories are excluded from Git tracking.*

---

## 📖 Practical Implementation

### 1. Git Initialization

Initialized Git version control in the Laravel project and checked the Git installation.

```bash
git --version
git init
git status
```

### 2. Git User Configuration

Configured the Git username and email address.

```bash
git config --global user.name "Shivang Pandya"
git config --global user.email "your-email@example.com"
```

Verify configuration:

```bash
git config --global --list
```

### 3. Initial Commit

Added Laravel project files to Git tracking and created the first commit.

```bash
git add .
git commit -m "Initial commit - Laravel project setup"
```

### 4. GitHub Repository Integration

Connected the project to the existing **Vibe Coding** GitHub repository.

```bash
git remote add origin https://github.com/shivangpandya1515-code/Vibe-Coding.git
git branch -M main
git push -u origin main
```

### 5. Branch Management

Created a separate branch for developing and testing new features.

```bash
git branch feature-update
git switch feature-update
git branch
```

### 6. Making Project Changes

Modified the Laravel homepage file:

`laravel-app/resources/views/welcome.blade.php`

Added an updated heading to demonstrate project modifications.

After modifying the file:

```bash
git status
git add .
git commit -m "Update Laravel homepage using feature branch"
```

### 7. Branch Merging

Switched to the main branch and merged the feature branch.

```bash
git switch main
git merge feature-update
```

This integrated the changes from the feature branch into the main branch.

### 8. Pushing Updates to GitHub

Uploaded the latest committed changes to the remote repository.

```bash
git push origin main
```

### 9. Pulling Updates from GitHub

Retrieved the latest changes from the remote repository.

```bash
git pull origin main
```

### 10. Merge Conflict Creation

Created a new branch to demonstrate merge conflict resolution.

```bash
git switch -c conflict-demo
```

Modified the same heading in the Laravel homepage with Version A.

```bash
git add .
git commit -m "Update homepage with Version A"
```

Switched to the main branch and modified the same heading with Version B.

```bash
git switch main
git add .
git commit -m "Update homepage with Version B"
```

### 11. Merge Conflict Resolution

Attempted to merge the conflict-demo branch into main.

```bash
git merge conflict-demo
```

Git detected a conflict because the same line had been modified differently in both branches.

Opened the conflicting file in Visual Studio Code and selected **Accept Both Changes** to retain both versions.

After resolving the conflict:

```bash
git add Practical-10/laravel-app/resources/views/welcome.blade.php
git commit -m "Resolve Git merge conflict in Laravel homepage"
```

### 12. Verification of Git History

Checked the project commit history and branch merging.

```bash
git log --oneline --graph --all
git status
```

### 13. Final GitHub Synchronization

Uploaded the final merge commit and project updates.

```bash
git push origin main
```

---

## 💻 Important Git Commands Reference

| Git Command | Description |
|---|---|
| `git init` | Initializes a Git repository |
| `git status` | Displays repository status |
| `git add .` | Stages all changes |
| `git commit -m "message"` | Creates a commit |
| `git log --oneline` | Displays commit history |
| `git branch` | Lists available branches |
| `git branch name` | Creates a branch |
| `git switch name` | Switches branches |
| `git switch -c name` | Creates and switches to a branch |
| `git merge name` | Merges another branch |
| `git pull origin main` | Retrieves remote updates |
| `git push origin main` | Uploads commits to GitHub |
| `git remote -v` | Displays remote repository URLs |

---

## 🌐 GitHub Repository

All Vibe Coding practicals are maintained in one GitHub repository.

**Repository Name:** Vibe Coding

**GitHub Repository Link:**  
https://github.com/shivangpandya1515-code/Vibe-Coding

The Practical-10 folder is maintained alongside the previous practicals in the same repository.

---

## 🚀 Updating a Deployed Laravel Project

When a Laravel application is deployed on an SSH-based hosting server, the latest version can be retrieved from GitHub.

Navigate to the deployed project directory and execute:

```bash
git pull origin main
```

Install production dependencies:

```bash
composer install --no-dev --optimize-autoloader
```

Clear and rebuild Laravel caches as required:

```bash
php artisan optimize:clear
```

For applications with database changes, run the appropriate migrations after taking a database backup:

```bash
php artisan migrate --force
```

**Note:** These are deployment update commands for an actual configured hosting environment. They should only be executed when the server, repository access, environment configuration, and deployment requirements are properly set up.

---

## 🔒 GitHub Security and Best Practices

- Never upload the `.env` file to GitHub.
- Exclude the `vendor/` directory from Git tracking.
- Use meaningful commit messages.
- Create separate branches for new features.
- Pull the latest changes before starting collaborative work.
- Resolve merge conflicts before completing a merge.
- Verify changes using `git status`.
- Keep project dependencies properly managed through Composer.

---

## 📸 Screenshots to Include

Capture and add the following screenshots to your practical documentation:

1. Git initialization in VS Code terminal.
2. Git username and email configuration.
3. Initial Git commit.
4. Practical-10 uploaded to GitHub.
5. Feature branch creation.
6. Laravel homepage modification.
7. Successful feature branch merge.
8. Git pull operation.
9. Merge conflict detection.
10. Accept Both Changes in VS Code.
11. Successful merge conflict resolution.
12. Final Git commit history.
13. Final GitHub repository showing Practical-10.

---

## 📊 Learning Outcomes

After completing this practical, the following concepts were understood:

- Understanding Git and distributed version control.
- Initializing and managing Git repositories.
- Creating commits to maintain project history.
- Managing multiple development branches.
- Connecting local projects with GitHub.
- Pushing and pulling project updates.
- Merging changes between branches.
- Identifying and resolving merge conflicts.
- Maintaining project versions efficiently.
- Understanding how deployed Laravel applications can be updated through Git.

---

## ✅ Experiment Result

Successfully implemented Laravel project version management using Git and GitHub. Learned to create commits, manage branches, push and pull updates, merge changes, and resolve merge conflicts using Visual Studio Code.

---

## 👨‍🎓 Student Information

**Practical Subject:** Vibe Coding

**Project:** Laravel Version Management Using Git and GitHub

**Student:** Shivang Pandya

**Program:** Diploma in Computer Science Engineering

**Semester:** 5th Semester

**College:** Shree Labhubhai Trivedi Institute of Engineering and Technology - 954

---

<p align="center">

  **⭐ Practical-10 Completed Successfully ⭐**

  *Version Control • Collaboration • Project Management*

</p>