# Rollback assessment

The change is an initial, additive application migration. If rollback is required before data is relied upon, stop the local runtime and restore the previous Git revision and SQLite database snapshot. Do not reverse a migration containing editorial data without first exporting that data. The seed command is repeatable and can reconstruct its sample records after a clean database setup.
