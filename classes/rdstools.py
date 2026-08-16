# ************************************************************************
# Script: rdstools.py
# Author: Richard Knechtel
# Date: 06/08/2021
# Description: This Module contains a Class that contains AWS RDS Functions.
# Python Version: 3.8.x
#
# Note: Requires boto3:
# Install with: sudo pip install boto3
#
#************************************************************************

#---------------------------------------------------------[Imports]------------------------------------------------------

_modules = [
            'ast',
            'boto3',
            'botocore',
            'datetime',
            'errno',
            'logging',
            'os',
            'sys',
           ]

for module in _modules:
  try:
    locals()[module] = __import__(module, {}, {}, [])
  except ImportError:
    print('Error importing %s.' % module)

# Custom Modules:
from modules import genericfunctions as genfunc

#---------------------------------------------------------[Class]--------------------------------------------------------

# ###################################################################################
# Class:  RDS_Tools
class RDS_Tools:

  """
  Class:  RDS_Tools
  Description: This is a python class of RDS Functions
  
  Example usage:
    from rdstoolsclass import RDS_Tools \n
    rdstools = RDS_Tools()  \n
    snapshot_name = rdstools.get_rds_current_snapshot('companysql-test', 'automated')
  
  """

  # ###################################################################################
  # Function: __init__
  def __init__(self):

    """
    Function: __init__
    Description: This is the RDS Tools iniitializaion \n
    Parameters: self: 
                rdstools_client: A Boto3 RDS client
    Return: None
    """

    # Logging:
    # For Info and up logging
    LogLevel = logging.INFO
    # For Debug and up Logging:
    # LogLevel = logging.DEBUG

    # Initialize Logging:
    global RDSToolsLogger
    RDSToolsLogger = genfunc.InitScriptConsoleLogging(__name__, LogLevel)

    HasError = False

    # Initialize RDS Tools Client
    # Instantiate Boto3 RDSTools Functions Client:
    self.rdstools_client = boto3.client('rds')

  # ###################################################################################
  # Function: _clear
  def _clear(self):

    """
    Function: _clear
    Description: Clears the object of it's instance data.
    Parameters: self
    Return: None
    """

    self.rdstools_client = None

  # ###################################################################################
  # Function: get_rds_current_snapshot
  def get_rds_current_snapshot(self, db_instance, snapshot_type):

    """
    Function: get_rds_current_snapshot
    Description: This will get the most Current RDS Snapshot \n
    Parameters:
            self: function
            db_instance: DB Instance to filter on
            snapshot_type: Type of Snapshot
            (Possible values are: automated, manual, shared, public, awsbackup)
    return: Most Currente Snapshot Identifier
    """

    RDSToolsLogger.info('In RDSTools get_rds_current_snapshot()')

    identifier = None # Set to this until we set it.

    try:
      
      if len(snapshot_type.strip()) <= 0:
        snapshot_type = None
      
      RDSToolsLogger.info('RDSTools: Parameters Sent: {0}, {1}'.format(db_instance, snapshot_type))
      
      if snapshot_type or snapshot_type is not None:
        RDSToolsLogger.info('RDSTools: Attempting to find most Current Snapshot - with snapshot type of {0}.'.format(snapshot_type))
      else:
        RDSToolsLogger.info('RDSTools: Attempting to find most Current Snapshot.')
      
      # Get The Snapshot Description from the RDS Client:
      if snapshot_type or snapshot_type is not None:
        # snapshots = self.rdstools_client.describe_db_snapshots(SnapshotType=snapshot_type)['DBSnapshots']
        snapshots = self.rdstools_client.describe_db_snapshots(DBInstanceIdentifier=db_instance, SnapshotType=snapshot_type)['DBSnapshots']
      else:
        # snapshots = self.rdstools_client.describe_db_snapshots()['DBSnapshots']
        snapshots = self.rdstools_client.describe_db_snapshots(DBInstanceIdentifier=db_instance)['DBSnapshots']
      
      if RDSToolsLogger.isEnabledFor(logging.DEBUG):
        RDSToolsLogger.debug('RDSTools: Snapshots retrieved: {0}'.format((snapshots)))
        RDSToolsLogger.debug('RDSTools: db filter = {0}'.format(db_instance))
      
      # Get Snapshots:
      if not db_instance in (None, '') or not db_instance.strip():
        RDSToolsLogger.info('RDSTools: Looking for {0} in snapshots'.format(db_instance))
        snapshots = list(filter(lambda x: db_instance in 
                          x.get('DBInstanceIdentifier'), snapshots))
        
      if RDSToolsLogger.isEnabledFor(logging.DEBUG):
        if snapshots:
          RDSToolsLogger.debug('RDSTools: Snapshots retrieved - DBInstanceIdentifier: ')
          RDSToolsLogger.debug(str(snapshots))
      
      # Sort the Snapshots in Descending Order and get the most current entry:
      if RDSToolsLogger.isEnabledFor(logging.DEBUG):
        RDSToolsLogger.debug('RDSTools: Sorting Snapshot results')
        RDSToolsLogger.debug('RDSTools: snapshots = {0}'.format(str(snapshots)))
      
      # Get the most current snapshot
      most_current_snapshot = ''
      for idx in range(len(snapshots)):
        RDSToolsLogger.info('RDSTools: Snapshots[{0}] = {1}'.format(str(idx), str(snapshots[idx])))
        if idx == 0:
          most_current_snapshot = snapshots[idx]

        if snapshots[idx]['SnapshotCreateTime'] > most_current_snapshot['SnapshotCreateTime']:
          most_current_snapshot = snapshots[idx]

      # We found the most Current Snapshot:
      identifier = most_current_snapshot.get('DBSnapshotIdentifier')
  
      if RDSToolsLogger.isEnabledFor(logging.DEBUG):
        RDSToolsLogger.debug('RDSTools: Snapshot identifier = {0}'.format(identifier))
  
      if identifier:
        RDSToolsLogger.info('RDSTools: Most Current RDS SNapshot is: {0}'.format(identifier))
        return identifier
      else:
          HasError = True
          RDSToolsLogger.error('RDSTools: get_rds_current_snapshot() could not find the most current snapshot for database {0}'.format(db_instance))
          raise Exception('RDSTools: get_rds_current_snapshot() could not find the most current snapshot for database {0}'.format(db_instance))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Get RDS Current Snapshot had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: get_rds_current_snapshot().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: get_rds_current_snapshot() Had some sort of error with RDS Client.')
        
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return identifier


  # ###################################################################################
  # Function: get_rds_snapshot
  def get_rds_snapshot(self, snapshost_name):

    """
      Function: get_rds_snapshot
      Description: This will get a RDS Snapshot \n
      Parameters:
              self: function
              snapshost_name: Name of Snapshot to get
    """  
    
    RDSToolsLogger.info('In RDSTools get_rds_snapshot()')

    try:
      
      RDSToolsLogger.info('RDSTools: Attempting to find requested Snapshot: ' + snapshost_name)
      
      # Get The Snapshot Description from the RDS Client:
      snapshots = self.rdstools_client.describe_db_snapshots()['DBSnapshots']  
      
      if RDSToolsLogger.isEnabledFor(logging.DEBUG):
        RDSToolsLogger.debug('RDSTools: Snapshots retrieved: {0}'.format(str(snapshots)))
      
      # Get the most current snapshot
      requested_snapshot = ''
      for idx in range(len(snapshots)):
        RDSToolsLogger.info('RDSTools: Snapshots[{0}] = {1}'.format(str(idx), str(snapshots[idx])))
        # DBSnapshotIdentifier
        if snapshots[idx]['DBSnapshotIdentifier'] == snapshost_name:
          requested_snapshot = snapshots[idx]
  
      if requested_snapshot:
        RDSToolsLogger.info('RDSTools: Found the requested RDS Snapshot: {0}'.format(str(requested_snapshot)))
        return requested_snapshot
      else:
          HasError = True
          RDSToolsLogger.error('RDSTools: get_rds_snapshot() could not find the snapshot: {0}'.format(snapshost_name))
          raise Exception('RDSTools: get_rds_snapshot() could not find the snapshot: {0}'.format(snapshost_name))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Get RDS Snapshot had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: get_rds_snapshot().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: get_rds_snapshot() Had some sort of error with RDS Client.')
        
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return

  # ###################################################################################
  # Function: create_rds_snapshot
  def create_rds_snapshot(self, db_instance, custom_name):

    """
      Function: create_rds_snapshot
      Description: This will Create a RDS Snapshot \n
      Parameters: 
            self: function
            db_instance: DB Instance to create snapshot of
            custom_name: Custom Snapshot Name (Optional)
    """

    RDSToolsLogger.info('In RDSTools create_rds_snapshot()')

    try:
      
      # Creates a new DB snapshot
      
      timestamp = '{:%Y-%m-%d-%H-%M}'.format(datetime.datetime.now())
      if RDSToolsLogger.isEnabledFor(logging.DEBUG):
        RDSToolsLogger.debug('RDSTools: Timestamp: {0}'.format(str(timestamp)))

      if custom_name:
        # With custom snapshot name:
        snapshot = "{0}-{1}-{2}".format(custom_name, db_instance, timestamp)
        RDSToolsLogger.info('RDSTools: snapshot = {0}'.format(snapshot))

      else:
        # With no custom snapshot name:
        snapshot = "{0}-{1}".format(db_instance, timestamp)
        RDSToolsLogger.info('RDSTools: snapshot = {0}'.format(snapshot))
      
      RDSToolsLogger.info('RDSTools: Attempting to create DB Snapshot. Shanpshot Name = {0} DB Instance = {1}'.format(snapshot, db_instance))
      self.rdstools_client.create_db_snapshot(DBSnapshotIdentifier=snapshot, DBInstanceIdentifier=db_instance)

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Create RDS Snapshot had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: create_rds_snapshot().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: create_rds_snapshot() Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in create_rds_snapshot()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])
      
    return HasError

  # ###################################################################################
  # Function: check_snapshot_status
  def check_snapshot_status(self, db_instance_name, source_type, duration):

    """
    Function: check_snapshot_status
    Description: This will check the status of a DB Snapshot. \n
    Parameters: 
               self: function
               db_instance_name: DB Instance to check deletion. \n
               source_type: Source Type (db-instance | db-parameter-group | db-security-group | db-snapshot | db-cluster | db-cluster-snapshot) \n
               duration: 1440 (1 day) | 2880 (2 days) | 10080 (7 days) | 11520 (8 days) \n
    Return: snapshotstatus: (string) status of Database Backup/Snapshot \n
                            Possible Values: \n
                            Running - Backup/Snapshot is not completed \n
                            Finished - Backup/Snapshot is completed \n
                            NotFound - In case of error. \n

    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rds.html#RDS.Client.describe_events

    """

    snapshotstatus = "Running" # Default
    
    try:
    
      # Check DB Snapshot Status
    
      RDSToolsLogger.info('RDSTools: check_snapshot_status: Checking RDS Snapshot Status') 
  
      response = self.rdstools_client.describe_events(SourceIdentifier=db_instance_name, SourceType=source_type, Duration=duration)
      RDSToolsLogger.info(F'RDSTools: RDS Describe Events Response: {str(response)}')
      events = response['Events']
      RDSToolsLogger.info(F'RDSTools: RDS Describe Events - Events: {events}')
      
      for event in events:
        RDSToolsLogger.info(F'RDSTools: RDS Describe Events - Event: {event}')
        if 'Finished DB Instance backup' in event['Message']:
          RDSToolsLogger.info('RDSTools: Backup/Snapshot is Done.')
          snapshotstatus = 'Finished'
          break

      RDSToolsLogger.info(f'RDSTools: check_snapshot_status: Return Status = {snapshotstatus}')
    
    except botocore.exceptions.ClientError as ce:
      HasError = True
      snapshotstatus = 'NotFound'
      RDSToolsLogger.error('The RDSTools Check DB Status had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: check_snapshot_status().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise ce

    except Exception as e:
      HasError = True
      snapshotstatus = 'NotFound'
      RDSToolsLogger.error('We had some unforseen error in check_db_status()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return snapshotstatus
  
  # ###################################################################################
  # Function: poll_snapshot_availability
  def poll_snapshot_availability(self, snapshot_name):

    """
    Function: poll_snapshot_availability
    Description: This will poll a snapshot and wait for it to be completed. \n
    Parameters: 
               self: function
               snapshot_name: Snapshot Name to check availability for. \n
    Return: is_available: (boolean) is snapshot available or not \n
  
    Note: Polls RDS.Client.describe_db_snapshots() every 15 seconds until a 
          successful state is reached. 
          An error is returned after 40 failed checks.
  
    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rds.html#RDS.Waiter.DBSnapshotCompleted
  
    """

    is_available = False # Default to False - until we know it's True

    try:
    
      # Poll to make sure Snapshot was Completed
    
      RDSToolsLogger.info('RDSTools: Checking for Snapshot Availability.') 
      waiter = self.rdstools_client.get_waiter('db_snapshot_completed')
      waiter.wait(DBSnapshotIdentifier=snapshot_name)
    
      # If we get here without error - Snapshot is avaialble
      is_available = True

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Poll Snapshot Availability had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: poll_snapshot_availability().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: poll_snapshot_availability() Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in poll_snapshot_availability()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return is_available
  

  # ###################################################################################
  # Function: delete_db_snapshot
  def delete_db_snapshot(self, snapshot_name):

    """
    Function: delete_db_snapshot
    Description: This will Delete a RDS Snapshot \n
    Parameters: 
             self: function
             snapshot_name: Name of the Snapshot to delete
    """
    
    RDSToolsLogger.info('In RDSTools delete_db_snapshot()')

    try:

      # Delete a DB snapshot
      RDSToolsLogger.info('RDSTools: Attempting to Delete DB Snapshot: ' + snapshot_name)
      self.rdstools_client.delete_db_snapshot(DBSnapshotIdentifier=snapshot_name)

    except self.rdstools_client.exceptions.InvalidDBSnapshotStateFault as idbssf:
      HasError = True
      RDSToolsLogger.error('RDSTools: delete_db_snapshot() - DB Snapshot {0} is in an Invalid State.'.format(snapshot_name))
      raise Exception('RDSTools: delete_db_snapshot() - DB Snapshot {0} is in an Invalid State.'.format(snapshot_name))
  
    except self.rdstools_client.exceptions.DBSnapshotNotFoundFault as dbsnff:
      HasError = True
      RDSToolsLogger.error('RDSTools: delete_db_snapshot() - DB Snapshot {0}  was not found.'.format(snapshot_name))
      raise Exception('RDSTools: delete_db_snapshot() - DB Snapshot {0}  was not found.'.format(snapshot_name))
    
    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Delete DB Snapshot had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: delete_db_snapshot().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: delete_db_snapshot() Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in delete_db_snapshot()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])
      
    return HasError

  # ###################################################################################
  # Function: poll_snapshot_deleted
  def poll_snapshot_deleted(self, snapshot_name):

    """
    Function: poll_snapshot_deleted
    Description: This will poll a snapshot and wait for it to be deleted. \n
    Parameters: 
               self: function
               snapshot_name: Snapshot Name to check if deleted. \n
    Return: is_deleted: (boolean) is snapshot deleted or not
  
    Note: Polls RDS.Client.describe_db_snapshots() every 30 seconds until a 
          successful state is reached. 
          An error is returned after 60 failed checks.
  
    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rds.html#RDS.Waiter.DBSnapshotDeleted

  """

    is_deleted = False # Default to False - until we know it's True

    try:
    
      # Poll to make sure Snapshot was Deleted
    
      RDSToolsLogger.info('RDSTools: Checking if DB Snapshot was deleted.') 
      waiter = self.rdstools_client.get_waiter('db_snapshot_deleted')
      waiter.wait(DBSnapshotIdentifier=snapshot_name)
    
      # If we get here without error - Snapshot is deleted
      is_deleted = True

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Poll Shopshot Deleted had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: poll_snapshot_deleted(().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: poll_snapshot_deleted() Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in poll_snapshot_deleted()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return is_deleted

  # ###################################################################################
  # Function: restore_rds_snapshot
  def restore_rds_snapshot(self, db_instance_name, snapshot_name, db_subnet_group, vpc_security_group_ids, db_option_group, db_parameter_group, db_tags):

    """
    Function: restore_rds_snapshot
    Description: This will Restore a RDS Snapshot \n
    Parameters: 
               self: function
               db_instance_name: DB Instance to restore to
               snapshot_name: Snapshot Name to restore
               db_subnet_group: Database Subnet Group
               vpc_security_group_ids: VPC Security Groupo ID's
               db_option_group: Database Option Group
               db_parameter_group: Database Parameter Group
               db_tags: Tags for Restored Snapshot
    Return: Restored DB Name

    """
    
    RDSToolsLogger.info('RDSTools: In RDSTools restore_rds_snapshot()')
    restore_db_name = db_instance_name

    try:
    
      # Restore a DB snapshot
    
      RDSToolsLogger.info('Attempting to Restore DB Snapshot. Shanpshot Name = {0} DB Instance = {1}'.format(snapshot_name, db_instance_name))
      self.rdstools_client.restore_db_instance_from_db_snapshot(DBInstanceIdentifier=db_instance_name,DBSnapshotIdentifier=snapshot_name,DBSubnetGroupName=db_subnet_group,VpcSecurityGroupIds=vpc_security_group_ids,OptionGroupName=db_option_group,DBParameterGroupName=db_parameter_group,Tags=db_tags)
  
    except self.rdstools_client.exceptions.InvalidDBSnapshotStateFault as idbssf:
      HasError = True
      RDSToolsLogger.error('RDSTools: restore_rds_snapshot() - DB Snapshot {0} is in an Invalid State.'.format(snapshot_name))
      raise Exception('RDSTools: restore_rds_snapshot() - DB Snapshot {0} is in an Invalid State.'.format(snapshot_name))
 
    except self.rdstools_client.exceptions.DBSnapshotNotFoundFault as dbsnff:
      HasError = True
      RDSToolsLogger.error('RDSTools: restore_rds_snapshot() - DB Snapshot {0} was not found.'.format(snapshot_name))
      raise Exception('RDSTools: restore_rds_snapshot() - DB Snapshot {0} was not found.'.format(snapshot_name))

    except self.rdstools_client.exceptions.DBInstanceAlreadyExistsFault as dbiae:
      HasError = True
      RDSToolsLogger.error('RDSTools: restore_rds_snapshot() - DB instance {0} already exists.'.format(db_instance_name))
      raise Exception('RDSTools: restore_rds_snapshot() - DB instance {0} already exists.'.format(db_instance_name))
  
    except self.rdstools_client.exceptions.InvalidRestoreFault as ire:
      HasError = True
      RDSToolsLogger.error('RDSTools: restore_rds_snapshot() - We had an Invalid Restore Fault trying to restore DB Snapshot {0}',format(snapshot_name))
      raise Exception('RDSTools: restore_rds_snapshot() - DB instance {0} already exists.'.format(db_instance_name))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Restore DB Snapshot had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: restore_rds_snapshot().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: restore_rds_snapshot() Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in restore_rds_snapshot()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])
      if isinstance(botocore.exceptions.ClientError, Exception):
        RDSToolsLogger.error('Error Code: {0}'.format(e.response['Error']['Code']))
        RDSToolsLogger.error('Error Message: {0}'.format(e.response['Error']['Message']))
    
    return restore_db_name

  # ###################################################################################
  # Function: poll_db_available
  def poll_db_available(self, db_instance_name):

    """
    Function: poll_db_available
    Description: This will poll a DB instance and wait for it to become available. \n
    Parameters: 
               self: function
               db_instance_name: DB Instance to check availability for. \n
    Return: is_available: (boolean) is DB instnace available or not

    Note: Polls RDS.Client.describe_db_instances() every 30 seconds until a 
          successful state is reached. 
          An error is returned after 60 failed checks.

   Reference:
   https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rds.html#RDS.Waiter.DBInstanceAvailable
  
    """

    is_available = False # Default to False - until we know it's True

    try:
    
      # Poll to make sure Snapshot Restore is done
    
      RDSToolsLogger.info('RDSTools: Polling DB Instance Availability.') 
      waiter = self.rdstools_client.get_waiter('db_instance_available')
      waiter.wait(DBInstanceIdentifier=db_instance_name)
    
      # If we get here without error - DB Insance is avaialble
      is_available = True

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Poll DB Available had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: poll_db_available().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: poll_db_available() Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in poll_db_available()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return is_available

  # ###################################################################################
  # Function: check_db_status
  def check_db_status(self, db_instance_name):

    """
    Function: check_db_status
    Description: This will check the status of a DB instance. \n
    Parameters: 
               self: function
               db_instance_name: DB Instance to check deletion. \n
    Return: dbstatus: (string) status of Database

    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rds.html#RDS.Client.describe_db_instances

    """

    returnstatus = "notfound" # Default
    
    try:
    
      # Check DB Instnace Status
    
      RDSToolsLogger.info('RDSTools: check_db_status: Checking DB Instance Status') 
  
      response = self.rdstools_client.describe_db_instances(DBInstanceIdentifier=db_instance_name)
      RDSToolsLogger.info('RDSTools: DB Instance response: {0}'.format(str(response)))
      
      returnstatus = response['DBInstances'][0]['DBInstanceStatus']
      RDSToolsLogger.info('RDSTools: check_db_status: DB Instance Status: {0}'.format(returnstatus))

      RDSToolsLogger.info('RDSTools: check_db_status: Return Status = {0}'.format(returnstatus))

    except self.rdstools_client.exceptions.DBInstanceNotFoundFault as dbinfe:
      HasError = True
      RDSToolsLogger.error('RDSTools: check_db_status() - DB Instance {0} was not found.'.format(db_instance_name))
      raise dbinfe
    
    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Check DB Status had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: check_db_status().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      if not isinstance(ce, self.rdstools_client.exceptions.DBInstanceNotFoundFault):
        raise ce

    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in check_db_status()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])
      if not isinstance(e, self.rdstools_client.exceptions.DBInstanceNotFoundFault):
        raise e

    return returnstatus

  # ###################################################################################
  # Function: delete_rds_db_instance
  def delete_rds_db_instance(self, db_instance,skip_final_snapshot,delete_automated_backups):

    """
    Function: delete_rds_db_instance
    Description: This will delete an RDS Database Instance \n
    Parameters: 
               self: function
               db_instance: DB Instance to delete
               skip_final_snapshot: Skip a Final Snapshot of DB (True or False)
               delete_automated_backups: Delete all automated backups (True or False)
 
    IMPORTANT Note: \n
    If it is ever decided to use this code to delete -any- Database \n
    That is not from a snapshot: \n
    Change this function to take in two additional parameters: \n
    skip_final_snapshot \n
    final_db_snapshot_identifier \n
    See:
    https://boto3.amazonaws.com/v1/documentation/api/1.17.47/reference/services/rds.html#RDS.Client.delete_db_instance
  
    """

    RDSToolsLogger.info('RDSTools: In RDSTools delete_rds_db_instance()')
  
    try:
      
      # Delete a RDS DB Instance
      
      RDSToolsLogger.info('RDSTools: Attempting to Delete RDS DB Instance = {0}'.format(db_instance))
      self.rdstools_client.delete_db_instance(DBInstanceIdentifier=db_instance,SkipFinalSnapshot=bool(skip_final_snapshot),DeleteAutomatedBackups=bool(delete_automated_backups))

    except self.rdstools_client.exceptions.DBInstanceNotFoundFault as dbinfe:
      HasError = True
      RDSToolsLogger.error('RDSTools: delete_rds_db_instance() - DB Instance {0} was not found.'.format(db_instance))
      raise Exception('RDSTools: delete_rds_db_instance() - DB Instance {0} was not found.'.format(db_instance))

    except self.rdstools_client.exceptions.InvalidDBInstanceStateFault as idbise:
      HasError = True
      RDSToolsLogger.error('RDSTools: delete_rds_db_instance() - Invalid Database Instance state for DB instance {0}.'.format(db_instance))
      raise Exception('RDSTools: delete_rds_db_instance() - Invalid Database Instance state for DB instance {0}.'.format(db_instance))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Delete RDS DB Instance had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: delete_rds_db_instance().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: delete_rds_db_instance() Had some sort of error with RDS Client.')
      
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in delete_rds_db_instance()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])
      
    return HasError

  # ###################################################################################
  # Function: poll_db_deleted
  def poll_db_deleted(self, db_instance):

    """
    Function: poll_db_deleted
    Description: This will poll a DB instance and wait for it to be deleted. \n
    Parameters: 
               self: function
               db_instance: DB Instance to check deletion. \n
    Return: is_deleted: (boolean) is DB instance deleted or not

    Note: Polls RDS.Client.describe_db_instances() every 30 seconds until a 
          successful state is reached. 
          An error is returned after 60 failed checks.

    Reference:
    https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/rds.html#RDS.Waiter.DBInstanceDeleted

    """

    is_deleted = False # Default to False - until we know it's True

    try:
    
      # Poll to make sure DB Instance is deleted
      rds_client = boto3.client('rds')
    
      RDSToolsLogger.info('RDSTools: Checking if DB Instance was deleted.') 
      waiter = self.rdstools_client.get_waiter('db_instance_deleted')
      waiter.wait(DBInstanceIdentifier=db_instance)
    
      # If we get here without error - DB Insance is deleted
      is_deleted = True

    except botocore.exceptions.ClientError as ce:
      HasError = True
      RDSToolsLogger.error('The RDSTools Poll DB Deleted had an error. See the Error Code and Message for details.')
      RDSToolsLogger.error('RDSTools: ClientError: poll_db_deleted().')
      RDSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      RDSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('RDSTools: poll_db_deleted()) Had some sort of error with RDS Client.')
    
    except Exception as e:
      HasError = True
      RDSToolsLogger.error('We had some unforseen error in poll_db_deleted()!')
      RDSToolsLogger.error('Exception Information= ')
      RDSToolsLogger.error(sys.exc_info()[0])
      RDSToolsLogger.error(sys.exc_info()[1])
      RDSToolsLogger.error(sys.exc_info()[2])

    return is_deleted

