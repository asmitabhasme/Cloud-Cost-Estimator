print("Cloud Cost Estimator")

ec2_hours = float(input("Enter EC2 usage hours: "))
s3_storage = float(input("Enter S3 storage in GB: "))

ec2_cost = ec2_hours * 0.10
s3_cost = s3_storage * 0.023

total_cost = ec2_cost + s3_cost

print("\n----- Cost Report -----")
print("EC2 Cost = $", ec2_cost)
print("S3 Cost = $", s3_cost)
print("Total Cost = $", total_cost)
