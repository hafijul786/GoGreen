# Carbon Offset Calculator - Professional Testing Guide

## 📋 Overview

This guide provides step-by-step instructions to **verify that your Carbon Offset Calculator is REAL, ACCURATE, and DATABASE-DRIVEN**.

**Estimated Testing Time:** 30-45 minutes  
**Difficulty Level:** Beginner-Friendly  
**Professional Standard:** Final Year Evaluation + Hackathon Ready

---

## Part 1: Pre-Testing Checklist

### Before You Start

- [ ] Django server is running (`python manage.py runserver`)
- [ ] You can access http://localhost:8000 in your browser
- [ ] You can access http://localhost:8000/admin in your browser
- [ ] Database is initialized (migrations applied)
- [ ] You have admin credentials (or superuser account)

### Verification Command (Optional)
Open PowerShell and run:
```powershell
# Verify Django setup
python manage.py check

# This should say: "System check identified no issues"
```

---

## Part 2: Understanding What We're Testing

### The Carbon Offset Formula
```
Total CO₂ Offset = Number of Living Trees × 21 kg/year
```

### Example Calculations
| Trees | CO₂ per Year | Formatted Output |
|-------|-------------|-----------------|
| 0 | 0 kg | 0.00 metric tons/year |
| 1 | 21 kg | 0.02 metric tons/year |
| 10 | 210 kg | 0.21 metric tons/year |
| 100 | 2,100 kg | 2.1 metric tons/year |
| 1,000 | 21,000 kg | 21.0 metric tons/year |

### What We're Verifying
✅ Calculator uses actual database tree count  
✅ Only counts trees with `status='alive'`  
✅ Formula is exactly: trees × 21  
✅ Output never goes negative  
✅ Calculation updates when database changes  
✅ Pages don't crash with edge cases  

---

## Part 3: Initial Database State Test

### Step 1: Check Current Tree Count

**Objective:** Know the baseline tree count before testing

**Instructions:**

1. Open browser → http://localhost:8000/admin
2. Log in with admin credentials
3. Click on **Trees** in the admin panel
4. Look at the **total count** (usually shows "X objects" at bottom)

**Expected Result:**
- You see the total number of trees currently in database
- This is your baseline count

**Example Screenshot Info:**
```
Django Administration > Trees
  Search: [___________]
  Filter options here
  
  Table of all trees...
  
  Total shown: X of X objects
                      ^ This is your count
```

### Step 2: Note the Baseline Value

Write down the current tree count:
```
BASELINE TREE COUNT: _____ trees
```

### Step 3: Calculate Expected CO₂ Offset

**Manual Calculation:**
```
Baseline Count × 21 = Expected kg/year
Example: 5 trees × 21 = 105 kg/year = 0.105 metric tons/year
```

Your Calculation:
```
_____ trees × 21 = _____ kg/year

Metric Tons = _____ kg / 1000 = _____.__ metric tons/year
```

---

## Part 4: Verify Current Output on Home Page

### Step 1: View Home Page

**Instructions:**
1. Open browser → http://localhost:8000/
2. Look for carbon offset information (usually near statistics)

### Step 2: Compare Values

**Check if displayed values match your calculation:**

| Value | Expected (Calculated) | Actual (Displayed) | ✓/✗ |
|-------|----------------------|-------------------|-----|
| Trees Count | _____ | _____ | |
| CO₂/Year (kg) | _____ | _____ | |
| CO₂/Year (tons) | _____ | _____ | |

**What to Look For:**
```
If Expected = 105 kg/year (0.105 metric tons/year)

You should see EITHER:
✓ "105 kg/year"
✓ "0.1 metric tons/year" (rounded)
✓ "0.105 metric tons/year" (exact)
```

### ✓ Verification
- [ ] Displayed carbon value matches calculated value
- [ ] Format is professional (with commas for large numbers)
- [ ] Unit is clearly shown (kg or metric tons)

---

## Part 5: Test Database Changes - Add Trees

### Test 5A: Add One Tree

**Objective:** Verify calculation updates when you add a tree

**Instructions:**

1. Go to Admin → Trees → Add Tree
2. Fill in required fields:
   - **Name:** "Test Tree 1"
   - **Species:** "Oak" (or any choice)
   - **Location:** Select any location
   - **Status:** Set to **"alive"** (IMPORTANT!)
   - Other fields: Fill as needed
3. Click **Save**

**Expected System Behavior:**
- Tree is added to database
- Database now has: BASELINE + 1 tree
- Carbon offset should increase by 21 kg/year

### Test 5B: Verify Increase on Home Page

**Instructions:**

1. Open http://localhost:8000 in browser
2. Refresh page (Ctrl+R or Cmd+R)
3. Check carbon offset value

**Expected Result:**
```
Before: BASELINE value
After: BASELINE value + 21 kg (approximately 0.021 metric tons)
```

**Example:**
```
Before: 5 trees = 105 kg/year
After adding 1 tree: 6 trees = 126 kg/year
Increase: 21 kg/year ✓ CORRECT
```

### Verification Checklist
- [ ] New tree appears in admin panel
- [ ] Carbon value increased by exactly 21 kg
- [ ] No page errors or crashes
- [ ] Value updated WITHOUT server restart

---

## Part 6: Test Multiple Tree Additions

### Step 1: Add Multiple Trees

**Objective:** Test calculation with multiple additions

**Instructions:**

Repeat Part 5 at least **3 more times** to add more trees:
- Add "Test Tree 2"
- Add "Test Tree 3"
- Add "Test Tree 4"

Each time:
1. Admin → Trees → Add Tree
2. Set **Status = "alive"**
3. Save

### Step 2: Track Expected Values

**Calculation Table:**

| Action | Tree Count | Expected CO₂ | Refresh Page | Actual Value | ✓/✗ |
|--------|-----------|-------------|--------------|-------------|-----|
| Baseline | _____ | _____kg | - | _____ | |
| +Tree 1 | +1 | _____ kg | Yes | _____ | |
| +Tree 2 | +1 | _____ kg | Yes | _____ | |
| +Tree 3 | +1 | _____ kg | Yes | _____ | |
| +Tree 4 | +1 | _____ kg | Yes | _____ | |

### Step 3: Verify Pattern

**Check:**
```
Does each new tree add exactly 21 kg/year?

If YES: ✓ Calculator is working correctly
If NO: ✗ There's an issue to investigate
```

---

## Part 7: Test Dead/Unhealthy Trees Don't Count

### Step 1: Change Tree Status

**Objective:** Verify only "alive" trees are counted

**Instructions:**

1. Go to Admin → Trees
2. Select one of your test trees
3. Change **Status** from "alive" to "dead" (or "unhealthy")
4. Click **Save**

**Expected Result:**
- Tree still exists in database
- But carbon offset should DECREASE by 21 kg

### Step 2: Verify Decrease

**Instructions:**

1. Refresh home page (http://localhost:8000/)
2. Check carbon value

**Expected:**
```
Before marking dead: X kg
After marking dead: X - 21 kg

Example:
Before: 126 kg (6 trees alive)
After: 105 kg (5 trees alive, 1 dead)
Decrease: 21 kg ✓ CORRECT
```

### Verification Checklist
- [ ] Dead tree still visible in admin
- [ ] Carbon offset decreased by 21 kg
- [ ] Calculation uses only "alive" status
- [ ] No crash or error

---

## Part 8: Test Tree Deletion

### Step 1: Delete a Tree

**Objective:** Verify calculation adjusts when trees are removed

**Instructions:**

1. Go to Admin → Trees
2. Click on one of your test trees
3. Scroll down, click **Delete** button
4. Confirm deletion

**Expected Result:**
- Tree is completely removed from database
- Carbon offset decreases by 21 kg

### Step 2: Verify Deletion Impact

**Instructions:**

1. Refresh home page
2. Verify tree count decreased
3. Verify CO₂ offset decreased by 21 kg

**Expected:**
```
Before deletion: X trees = X kg CO₂/year
After deletion: (X-1) trees = (X-21) kg CO₂/year
```

### Verification Checklist
- [ ] Tree is removed from database
- [ ] Carbon value decreased exactly 21 kg
- [ ] No crash or error

---

## Part 9: Test Edge Cases

### Edge Case 1: Zero Trees

**Objective:** Verify calculator handles empty database gracefully

**Instructions:**

1. Admin → Trees → Delete all trees (or set status to "dead")
2. Refresh home page

**Expected Result:**
```
Trees: 0
CO₂ Offset: 0 kg/year (or 0.00 metric tons/year)
✓ No error
✓ No crash
✓ No negative values
```

### Edge Case 2: Large Numbers

**Objective:** Verify calculator works with many trees

**Instructions:**

1. Use Django shell to add 1,000 test trees (or add manually)

**Command (PowerShell):**
```powershell
python manage.py shell
# Inside Django shell:
from trees.models import Tree, Location
loc = Location.objects.first()
for i in range(1000):
    Tree.objects.create(name=f"Bulk Tree {i}", status='alive', location=loc)
exit()
```

**Expected Result:**
```
Trees: 1000
CO₂ Offset: 21,000 kg/year (21.0 metric tons/year)
✓ Proper number formatting (comma separators)
✓ No performance slowdown
✓ Page loads quickly
```

### Edge Case 3: Mixed Statuses

**Objective:** Verify only "alive" trees count

**Instructions:**

1. Create 10 trees with status="alive"
2. Create 10 trees with status="dead"
3. Refresh home page

**Expected Calculation:**
```
Total Trees in DB: 20
Alive Trees: 10
Counted in CO₂: 10 × 21 = 210 kg/year

✓ Shows 210 kg (only alive)
✗ Does NOT show 420 kg (all)
```

---

## Part 10: Test Different Views/Pages

### View 1: Home Page
**URL:** http://localhost:8000/
**Expected:** Carbon offset displayed with global count

### View 2: Public Trees View
**URL:** http://localhost:8000/trees/
**Expected:** Carbon offset shown with all public trees

### View 3: Location Detail
**URL:** http://localhost:8000/location/[location-id]/
**Expected:** Carbon offset for that specific location only

### View 4: Location Dashboard
**URL:** http://localhost:8000/dashboard/
**Expected:** Carbon offset per location + global total

**Verification Checklist:**
- [ ] All views display carbon data
- [ ] Values are correct for each view
- [ ] No 404 errors
- [ ] No crash or exception

---

## Part 11: Verify Code Quality (No Hardcoded Values)

### How to Check the Source Code

**Step 1: View the Utils File**

Open: `trees/utils.py`

**Look for:**
```python
CO2_ABSORPTION_PER_TREE_PER_YEAR_KG = 21  # ✓ Constant defined

def calculate_carbon_offset():
    trees = Tree.objects.filter(status='alive').count()  # ✓ Uses ORM
    kg = trees * CO2_ABSORPTION_PER_TREE_PER_YEAR_KG    # ✓ Uses constant
    ...
```

**Verification Checklist:**
- [ ] 21 kg is defined as a constant (not hardcoded in calculations)
- [ ] Uses `Tree.objects.filter(status='alive').count()` (not hardcoded numbers)
- [ ] Formula is: `trees × 21`
- [ ] No functions like `return 12345` (which would be hardcoded)

### Step 2: View the Views Integration

Open: `trees/views.py`

**Look for:**
```python
from .utils import calculate_carbon_offset

def home_view(request):
    carbon_data = calculate_carbon_offset()  # ✓ Calls function
    context = {'carbon_offset': carbon_data, ...}
    ...
```

**Verification Checklist:**
- [ ] Views import functions from `trees/utils.py`
- [ ] Views call `calculate_carbon_offset()` function
- [ ] Data is passed to templates via context
- [ ] No hardcoded values like `{'carbon_offset': '5.25'}` in context

---

## Part 12: Performance Test

### Test 1: Page Load Speed

**Objective:** Verify calculator doesn't slow down pages

**Instructions:**

1. Open home page (http://localhost:8000/)
2. Check browser developer tools (F12 → Network tab)
3. Note load time

**Expected Result:**
```
Load Time: < 2 seconds for typical database
Database Queries: 1-2 queries for carbon offset (not 100+)
```

### Test 2: Database Query Efficiency

**Instructions:**

Open Django shell:
```powershell
python manage.py shell
```

Run:
```python
from trees.utils import calculate_carbon_offset
import time

start = time.time()
result = calculate_carbon_offset()
end = time.time()

print(f"Time: {(end-start)*1000:.2f} ms")  # Should be < 100ms
print(f"Trees: {result['total_trees']}")
print(f"CO₂: {result['formatted_tons']}")
```

**Expected Result:**
```
Time: < 100 ms
✓ Fast and responsive
✓ Not making unnecessary queries
```

---

## Part 13: Error Handling Test

### Test 1: Missing Data Handling

**Objective:** Verify no crash if data is missing

**Instructions:**

Try accessing each view:
```
GET http://localhost:8000/
GET http://localhost:8000/trees/
GET http://localhost:8000/location/999/
GET http://localhost:8000/dashboard/
```

**Expected Result:**
```
✓ All pages load without crash
✓ Carbon offset shows 0 if no data
✓ No 500 error
✓ No exception in console
```

### Test 2: Database Error Handling

**Objective:** Verify graceful fallback if database error

**Instructions:**

In Django shell:
```python
from trees.utils import calculate_carbon_offset

# Try calling function multiple times
for i in range(10):
    result = calculate_carbon_offset()
    print(f"Call {i+1}: {result['total_trees']} trees")
```

**Expected Result:**
```
All calls succeed
✓ No exception
✓ Consistent results
✓ No database errors
```

---

## Part 14: Summary Testing Checklist

### Critical Tests (MUST PASS)
- [ ] Baseline calculation is correct
- [ ] Adding 1 tree increases CO₂ by 21 kg
- [ ] Adding 10 trees increases CO₂ by 210 kg
- [ ] Deleting trees decreases CO₂ proportionally
- [ ] Only "alive" trees are counted
- [ ] Dead/unhealthy trees don't count
- [ ] Zero trees = zero CO₂ (no crash)
- [ ] Large numbers format correctly

### Code Quality Tests (MUST PASS)
- [ ] No hardcoded values in calculations
- [ ] Uses Django ORM (Tree.objects.filter)
- [ ] Uses 21 kg constant
- [ ] Formula is exactly: trees × 21
- [ ] Imports are from utils module

### User Experience Tests (MUST PASS)
- [ ] Home page displays carbon offset
- [ ] All views show carbon data
- [ ] No crashes or 500 errors
- [ ] Data updates without page restart
- [ ] Large numbers show with formatting
- [ ] Professional output (units clearly shown)

### Performance Tests (SHOULD PASS)
- [ ] Page loads in < 2 seconds
- [ ] Database query takes < 100ms
- [ ] Handles 1000+ trees efficiently

---

## Part 15: Results Documentation

### Test Results Template

Use this template to document your testing:

```
CARBON OFFSET CALCULATOR - TEST RESULTS
Date: ________________
Tester: ________________

BASELINE TEST
=============
Initial Tree Count: _____ trees
Expected CO₂: _____ kg/year
Actual Display: _____ kg/year
Status: PASS / FAIL

ADD TREE TESTS
==============
Test 1: Add 1 tree
  Expected: +21 kg
  Actual: _____ kg
  Status: PASS / FAIL

Test 2: Add Multiple Trees
  Trees Added: _____
  Expected Total: _____ kg
  Actual Total: _____ kg
  Status: PASS / FAIL

DELETE TREE TESTS
=================
Test 1: Delete 1 tree
  Expected: -21 kg
  Actual: _____ kg
  Status: PASS / FAIL

STATUS CHANGE TEST
==================
Test 1: Alive to Dead
  Expected: -21 kg
  Actual: _____ kg
  Status: PASS / FAIL

EDGE CASE TESTS
===============
Test 1: Zero Trees
  Expected: 0 kg, No Crash
  Actual: _____ kg, Crash: YES/NO
  Status: PASS / FAIL

Test 2: 1000 Trees
  Expected: 21,000 kg, Proper Formatting
  Actual: _____ kg
  Status: PASS / FAIL

CODE QUALITY
============
Hardcoded Values: YES / NO
Uses Django ORM: YES / NO
Uses 21 kg Constant: YES / NO
Formula Correct: YES / NO
Status: PASS / FAIL

OVERALL RESULT: ✓ PASS / ✗ FAIL

Notes:
_____________________________________________
_____________________________________________
```

---

## Part 16: For Judges/Evaluators

### When Demonstrating to Judges

**Suggested Demonstration Script:**

1. **Show the Code** (2 minutes)
   - "Here's `trees/utils.py` - our calculation engine"
   - Point out: `CO2_ABSORPTION_PER_TREE_PER_YEAR_KG = 21`
   - Point out: `Tree.objects.filter(status='alive').count()`
   - Explain: "No hardcoded values, uses real database"

2. **Show Admin Panel** (1 minute)
   - Navigate to http://localhost:8000/admin
   - Show Trees list with count
   - Explain: "This is our live database"

3. **Live Calculation** (2 minutes)
   - Show home page with carbon offset displayed
   - Do manual calculation with judges
   - Show they match exactly

4. **Live Update** (2 minutes)
   - Add a new tree in admin
   - Refresh home page
   - Show carbon offset increased by exactly 21 kg
   - Explain: "No restart needed, updates in real-time"

5. **Discuss Quality** (1 minute)
   - "Calculation uses industry-standard 21 kg per tree"
   - "Only counts alive trees, not dead ones"
   - "Database-driven, not mock data"
   - "Production-ready for actual NGO use"

**Total Time:** 8 minutes (impressive and concise)

### Key Talking Points

**"Our Carbon Calculator is Real Because:"**

✅ Uses actual database tree count (Tree.objects.filter)  
✅ Uses industry-standard 21 kg CO₂/year per tree  
✅ Calculation updates when database changes  
✅ No hardcoded or mock values  
✅ Only counts trees with status='alive'  
✅ Works at any scale (tested with 1000+ trees)  
✅ Professional formatting for reports  

**"Why This Matters:"**

- NGOs can track actual environmental impact
- CSR reports can show real carbon offset
- Data is auditable and verifiable
- System scales to thousands of trees
- No external dependencies or APIs

---

## Part 17: Troubleshooting

### Problem: Carbon value doesn't change after adding tree

**Possible Causes:**
1. Tree status is not "alive"
   - **Fix:** Admin → Edit tree → Set status = "alive" → Save

2. Page not refreshed
   - **Fix:** Refresh browser (Ctrl+R or Cmd+R)

3. Server not running
   - **Fix:** Run `python manage.py runserver` in terminal

**Verification:**
```powershell
# Check if changes are in database
python manage.py shell
from trees.models import Tree
print(f"Total trees: {Tree.objects.count()}")
print(f"Alive trees: {Tree.objects.filter(status='alive').count()}")
```

### Problem: Page shows 500 error

**Possible Causes:**
1. Syntax error in views.py
2. Import error in utils.py
3. Database issue

**Fix:**
```powershell
# Check for errors
python manage.py check

# Check syntax
python -m py_compile trees/utils.py
python -m py_compile trees/views.py
```

### Problem: Values are wrong/don't match calculation

**Possible Causes:**
1. Using wrong tree count (counting all, not just alive)
2. Using wrong constant (not 21 kg)
3. Some trees being excluded

**Verification:**
```python
# In Django shell:
from trees.utils import calculate_carbon_offset
from trees.models import Tree

alive = Tree.objects.filter(status='alive').count()
print(f"Alive trees in DB: {alive}")

result = calculate_carbon_offset()
print(f"Calculator result: {result}")

# Verify manually
expected_kg = alive * 21
print(f"Expected: {expected_kg} kg")
print(f"Actual: {result['total_kg_per_year']} kg")
```

---

## Part 18: Final Verification

### All Tests Passed? Checklist

```
TESTING COMPLETE CHECKLIST

☐ Part 3: Initial database state known
☐ Part 4: Home page values match calculation
☐ Part 5: Single tree addition works (+21 kg)
☐ Part 6: Multiple tree additions work correctly
☐ Part 7: Dead trees don't count (no longer in calculation)
☐ Part 8: Deleted trees reduce carbon offset
☐ Part 9: Edge cases handled (0 trees, 1000 trees, mixed status)
☐ Part 10: All views display correct values
☐ Part 11: No hardcoded values found (code quality)
☐ Part 12: Performance is fast (< 2 seconds)
☐ Part 13: No crashes on errors
☐ Part 14: All critical tests passed
☐ Part 15: Results documented
☐ Part 16: Demo script prepared for judges

If ALL boxes are checked:
✅ CARBON OFFSET CALCULATOR IS PRODUCTION-READY
```

---

## Part 19: Success Criteria

### Your Calculator is REAL and ACCURATE if:

✅ **Database-Driven:** Uses actual tree count from database  
✅ **Formula Correct:** Uses exactly 1 tree = 21 kg CO₂/year  
✅ **Dynamic Updates:** Changes when database changes (no manual update needed)  
✅ **Status Aware:** Only counts trees with status='alive'  
✅ **No Hardcoding:** No fixed values like `return 12345`  
✅ **Graceful Errors:** No crashes, handles edge cases  
✅ **Professional Output:** Shows proper formatting (commas, units)  
✅ **Auditable:** Code is clean, documented, follows best practices  
✅ **Scalable:** Works efficiently with any number of trees  
✅ **Real-World Ready:** Suitable for actual NGO/CSR reporting  

---

## Part 20: Reporting Results

### If All Tests Pass

**You Can Confidently Say:**

> "Our Carbon Offset Calculator is a production-ready feature that uses real database data to calculate actual environmental impact. It implements the industry-standard 21 kg CO₂ per tree per year formula, updates dynamically as trees are planted or removed, and is suitable for official NGO sustainability reporting and corporate CSR initiatives."

### For Your Project Report/Presentation

**Include:**

1. **Testing Methodology**
   - Manual testing via admin panel
   - Edge case verification
   - Performance validation

2. **Results**
   - All critical tests passed
   - No hardcoded values
   - Professional formatting
   - Real database-driven

3. **Code Quality**
   - Follows Django best practices
   - Proper separation of concerns (utils.py vs views.py)
   - Error handling implemented
   - Well-documented

4. **Real-World Impact**
   - NGOs can track environmental contribution
   - CSR departments can generate reports
   - System scales to thousands of trees
   - Auditable and verifiable data

---

## Quick Reference: Expected Values

### Test Calculations

```
If you add these trees:

1 tree    → 21 kg/year   → 0.02 metric tons/year
5 trees   → 105 kg/year  → 0.10 metric tons/year
10 trees  → 210 kg/year  → 0.21 metric tons/year
50 trees  → 1,050 kg/year → 1.05 metric tons/year
100 trees → 2,100 kg/year → 2.1 metric tons/year
500 trees → 10,500 kg/year → 10.5 metric tons/year
1,000 trees → 21,000 kg/year → 21.0 metric tons/year
```

### Format Examples

Your calculator should show values like:
```
✓ "21 kg/year"
✓ "0.02 metric tons/year"
✓ "21,000 kg/year" (with comma for large numbers)
✓ "21.0 metric tons/year"

NOT like:
✗ "21.0000000 kg/year" (too many decimals)
✗ "21 kg" (missing "/year")
✗ "21000" (no formatting)
```

---

## Testing Complete!

Once you've completed all tests and documented results:

1. Save your testing results
2. Keep screenshots for presentation
3. Document any issues found and fixed
4. Prepare 5-minute demo for judges
5. You're ready to showcase a professional, production-ready feature!

---

**Status:** Ready for Testing  
**Difficulty:** Beginner-Friendly  
**Professional Level:** Final Year Project + Hackathon  
**Estimated Time:** 30-45 minutes  

**Next Step:** Follow the testing steps above and document your results! 🌳📊
