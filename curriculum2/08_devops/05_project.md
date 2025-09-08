## 📝 Project Problem Statement: DevOps with GitHub Actions

You are part of a development team building a small Python application.  
Your team wants to **automate testing** so that every time someone pushes code or creates a pull request, the code is automatically tested.  

Your job is to:

1. **Set up a Continuous Integration (CI) pipeline** using **GitHub Actions**.  
2. Make sure the pipeline:
   - Runs when code is pushed to the `main` branch or a pull request is opened.
   - Installs required dependencies from `requirements.txt`.
   - Runs automated tests using `pytest`.
3. If tests pass, the code is considered safe to merge.  
4. If tests fail, the team is alerted so they can fix the issue quickly.

---

### 🎯 Expected Outcome
- A `.github/workflows/ci.yml` file that automates:
  - Code checkout
  - Python setup
  - Installing dependencies
  - Running tests

This project simulates a **real-world DevOps pipeline** and teaches you how teams automate quality checks in software development.

---
