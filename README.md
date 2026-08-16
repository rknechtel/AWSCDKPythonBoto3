# Project: AWSCDKPythonBoto3  

This project is a collection of AWs CDk Python Boto3 code.  


**Source Repo Location:**  
[AWSCDKPythonBoto3](https://github.com/rknechtel/AWSCDKPythonBoto3)  
  
**Pyhon Version Used:**  
Python 3.8.10  

**Note:**  
This project uses the Amazon Boto3 Module.  

---  

**The RDS Tools Class (classes/rdstools.py) has these Functions:**  

- get_rds_current_snapshot(db_instance, snapshot_type)
- get_rds_snapshot(snapshot_name)
- create_rds_snapshot(snapshotname)
- delete_rds_snapsthot(snapshotname)
- restore_rds_snapshot(db_instance, snapshot_name)
- check_snapshot_status(db_instance_name, source_type, duration)
- delete_rds_db_instance(db_instance_name)
- check_db_status(db_instance_name)
- poll_snapshot_availability(snapshot_name)
- poll_snapshot_deleted(snapshot_name)
- poll_db_available(db_instance)
- poll_db_deleted(db_instance)

---  

**The DMS Tools Class (classes/dmstools.py) has these Functions:**  

- create_replication_subnet_group
- delete_replication_subnet_group
- create_replication_instance
- describe_replication_instances
- get_replication_instance_status
- delete_replication_instance
- create_endpoint
- describe_endpoints
- test_replication_instance_connection
- create_replication_task
- get_replication_task_status
- start_replication_task
- describe_replication_tasks
- describe_table_statistics
- delete_replication_task
- list_resource_tags
- tag_resource

---