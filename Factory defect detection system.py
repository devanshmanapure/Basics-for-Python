#Factory defect detection system
batches = {
    "Batch A": ["Pass", "Pass", "Fail", "Pass"],
    "Batch B": ["Fail", "Fail", "Pass"],
    "Batch C": ["Pass", "Pass", "Pass"]
}
for batch in batches:
    if "Fail" in batches[batch]:
        print(batch, ": Rejected")
    else:
        print(batch, ": Approved")