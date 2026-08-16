
# ************************************************************************
# Script: dmstools.py
# Author: Richard Knechtel
# Date: 06/08/2021
# Description: This Module contains a Class that contains AWS DMS Functions.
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
            'json',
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
from config import DMSToolsconfig as config
from modules import genericfunctions as genfunc

#---------------------------------------------------------[Class]--------------------------------------------------------

# ###################################################################################
# Class:  DMS_Tools
class DMS_Tools:
  """
  Class:  DMS_Tools
  Description: This is a python class of DMS Functions
  
  Example usage:
    from dmstools import DMS_Tools \n
    dmstools = DMSTools()  \n
  
  """


  # ###################################################################################
  # Function: __init__
  def __init__(self):
    """
    Function: __init__
    Description: This is the dms Tools iniitializaion \n
    Parameters: self: DMS_Tools class 
                dmstools_client: A Boto3 dms client
    Return: None
    """

    # Logging:
    # For Info and up logging
    LogLevel = logging.INFO
    # For Debug and up Logging:
    # LogLevel = logging.DEBUG
    
    # Initialize Logging:
    global DMSToolsLogger
    DMSToolsLogger = genfunc.InitScriptConsoleLogging(__name__, LogLevel)

    # Initialize DMS Tools Client
    # Instantiate Boto3 dmstools Functions Client:
    self.dmstools_client = boto3.client('dms')

  # ###################################################################################
  # Function: _clear
  def _clear(self):
    """
    Function: _clear
    Description: Clears the object of it's instance data.
    Parameters: self: DMS_Tools class
    Return: None
    """

    self.dmstools_client = None

  # ###################################################################################
  # Function: create_replication_subnet_group
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.create_replication_subnet_group
  def create_replication_subnet_group(self, group_identifier, group_description, subnet_ids, sng_tags):
    """
    Function: create_replication_subnet_group
    Description: Creates a Replication Subnet Group given a list of the subnet IDs in a VPC.
    Parameters: self: DMS_Tools class
                group_identifier: The name for the replication subnet group
                group_description: The description for the subnet group
                subnet_ids: One or more subnet IDs to be assigned to the subnet group (list)
                sng_tags: One or more tags to be assigned to the subnet group (list)
    Return: ReplicationSubnetGroup (dict)
    """

    response = None # Default until we populate

    try:
                          
      response = self.dmstools_client.create_replication_subnet_group(ReplicationSubnetGroupIdentifier=group_identifier, ReplicationSubnetGroupDescription=group_description, SubnetIds=subnet_ids, Tags=sng_tags)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Create Replication Subnet Group had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: create_replication_subnet_group().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: create_replication_subnet_group() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response


  # ###################################################################################
  # Function: delete_replication_subnet_group
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.delete_replication_subnet_group
  def delete_replication_subnet_group(self, group_identifier):
    """
    Function: delete_replication_subnet_group
    Description: Deletes the Replication Subnet Group.
    Parameters: self: DMS_Tools class
                group_identifier: The name for the Replication Subnet Group Identifier

    Return: ResponseMetadata (dict)
    """

    response = None # Default until we populate

    try:
                          
      response = self.dmstools_client.delete_replication_subnet_group(ReplicationSubnetGroupIdentifier=group_identifier)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Delete Replication Subnet Group had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: delete_replication_subnet_group().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: delete_replication_subnet_group() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  # ###################################################################################
  # Function: create_replication_instance
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.create_replication_instance
  def create_replication_instance(self, 
                                  instance_identifier,
                                  allocated_storage, 
                                  instance_class, 
                                  vpc_group_ids, 
                                  availability_zone, 
                                  engine_version,
                                  subnet_group_identifier, 
                                  ri_tags, 
                                  kms_key_id):
    """
    Function: create_replication_instance
    Description: Creates the replication instance.
    Parameters: self: DMS_Tools class
                instance_identifier: The replication instance identifier.
                instance_class: The compute and memory capacity of the replication instance as defined for the specified replication instance class.
                vpc_group_ids: Specifies the VPC security group to be used with the replication instance.
                availability_zone: The Availability Zone where the replication instance will be created.
                engine_version: DMS Engine Version.
                subnet_group_identifier: A subnet group to associate with the replication instance.
                ri_tags: One or more tags to be assigned to the replication instance.
                kms_key_id: An AWS KMS key identifier that is used to encrypt the data on the replication instance.
    Return: ReplicationInstance (dict)
    """

    response = None # Default until we populate

    try:

      # Check if our two list datatypes came in as strings, if so convert back to lists
      if vpc_group_ids and isinstance(vpc_group_ids, str):
        vpc_group_ids = ast.literal_eval(vpc_group_ids)     
      
      if ri_tags and isinstance(ri_tags, str):
        ri_tags = ast.literal_eval(ri_tags)

      if engine_version or engine_version is not None:
        response = self.dmstools_client.create_replication_instance(ReplicationInstanceIdentifier=instance_identifier, AllocatedStorage=allocated_storage, ReplicationInstanceClass=instance_class, VpcSecurityGroupIds=vpc_group_ids, AvailabilityZone=availability_zone, ReplicationSubnetGroupIdentifier=subnet_group_identifier, MultiAZ=False, EngineVersion=engine_version, Tags=ri_tags, KmsKeyId=kms_key_id, PubliclyAccessible=False)
      else:
        response = self.dmstools_client.create_replication_instance(ReplicationInstanceIdentifier=instance_identifier, AllocatedStorage=allocated_storage, ReplicationInstanceClass=instance_class, VpcSecurityGroupIds=vpc_group_ids, AvailabilityZone=availability_zone, ReplicationSubnetGroupIdentifier=subnet_group_identifier, MultiAZ=False, Tags=ri_tags, KmsKeyId=kms_key_id, PubliclyAccessible=False)

      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Create Replication Instance had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: create_replication_instance().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))

      if ce.response['Error']['Code'] == 'InsufficientResourceCapacityFault':
        DMSToolsLogger.error(f'DMS had insufficient Resources to create Replication Instance {instance_identifier}')
        # Send back error in response for ReplicationInstanceArn. Catch in Step Functions CheckInsufficientResourceCapacityFaultOne, CheckInsufficientResourceCapacityFaultTwo, CheckInsufficientResourceCapacityFaultThree
        response = {'ReplicationInstance': {'ReplicationInstanceArn': 'InsufficientResourceCapacityFault'}}
      else:
        # Note: We want the response sent back if we get an InsufficientResourceCapacityFault error.
        raise Exception('DMSTools: create_replication_instance() Had some sort of error with DMS Client.')

    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  
  # ###################################################################################
  # Function: describe_replication_instances
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.describe_replication_instances
  def describe_replication_instances(self, replication_instance_arn):
    """
    Function: describe_replication_instances
    Description: Describes a Replication Instance.
    Parameters: self: DMS_Tools class
                replication_instance_arn: The Amazon Resource Name (ARN) of the AWS DMS resource that the pending maintenance action applies to.
    Return: ReplicationInstances (dict)
    """

    response = None # Default until we populate

    try:

      # replication_instance_arn comes from: create_replication_instance() Response: ReplicationInstance.ReplicationInstanceArn
      ri_filters = "[{'Name': 'replication-instance-arn', 'Values': ['" + replication_instance_arn + "']}]"
      ri_filters = ast.literal_eval(ri_filters)
      response = self.dmstools_client.describe_replication_instances(Filters=ri_filters)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Describe Replication Instance had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: describe_replication_instances().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: describe_replication_instances() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  
  # #########################################################
  # Function: get_replication_instance_status
  def get_replication_instance_status(self, replication_instance_arn):
    """
    Function: get_replication_instance_status
    Description: Gets the Replication Instance Status
    Parameters: replication_instance_arn: Replication Instance ARN
    Return: status
    """
  
    try:
      DMSToolsLogger.info('Starting get_replication_instance_status()')
    
      # replication_instance_arn comes from: create_replication_instance() Response: ReplicationInstance.ReplicationInstanceArn
      DMSToolsLogger.info('DMSTools: Replication Instance ARN: {0}'.format(replication_instance_arn))

      filter = [{'Name': 'replication-instance-arn', 'Values': [replication_instance_arn]},]
      DMSToolsLogger.info('DMSTools: filter: {0}'.format(str(filter)))

      # response = self.dmstools_client.describe_replication_instances(replication_instance_arn)
      response = self.dmstools_client.describe_replication_instances(Filters=filter)

      DMSToolsLogger.info('DMSTools: Response: {0}'.format(str(response)))
  
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Get Replication Instance Status had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: get_replication_instance_status().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      if isinstance(ce, self.dmstools_client.exceptions.ResourceNotFoundFault):
        raise Exception(self.dmstools_client.exceptions.ResourceNotFoundFault)
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])
      if not isinstance(e, self.dmstools_client.exceptions.ResourceNotFoundFault):
      raise e

    return response


  # ###################################################################################
  # Function: delete_replication_instance
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.delete_replication_instance
  def delete_replication_instance(self, replication_instance_arn):
    """
    Function: delete_replication_instance
    Description: Deletes a Replication Instance.
    Parameters: self: DMS_Tools class
                replication_instance_arn: The Amazon Resource Name (ARN) of the AWS DMS resource that the pending maintenance action applies to.
    Return: ReplicationInstance (dict)
    """

    response = None # Default until we populate

    try:

      # replication_instance_arn comes from: create_replication_instance() Response: ReplicationInstance.ReplicationInstanceArn
      response = self.dmstools_client.delete_replication_instance(ReplicationInstanceArn=replication_instance_arn)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
    
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Delete Replication Instance had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: delete_replication_instance().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: delete_replication_instance() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  
  # ###################################################################################
  # Function: create_endpoint
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.create_endpoint
  # NOTE: This function still needs to be worked out.
  def create_endpoint(self, endpoint_type, environment, source_vals, target_vals):
    """
    Function: create_endpoint
    Description: Creates a Source or Target Endpoint.
    Parameters: self: DMS_Tools class
                endpoint_type: The type of endpoint. Valid values are 'source' and 'target'.
                environment: Environment. Valid values are 'dev', 'qa', 'staging', 'prod'
                source_vals: The configuration values for a Source Endpoint (JSON)
                             If not a Source Endpoint send empty.
                             Fields:
                             EndpointIdentifier
                             EngineName
                             DatabaseName
                             KmsKeyId
                             Tags list((dict))
                             SslMode
                             MicrosoftSQLServerSettings (dict): 
                               Port
                               DatabaseName
                               ServerName
                               SecretsManagerAccessRoleArn
                               SecretsManagerSecretId (Secrets ARN)
                target_vals: The configuration values for a Target Endpoint (JSON)
                             If not a Target Endpoint send empty.
    """

    response = None # Default until we populate

    try:

      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.info('DMSTools: create_endpoint: Endpoint Type: {0}'.format(endpoint_type))
        DMSToolsLogger.info('DMSTools: create_endpoint: Environment: {0}'.format(environment))
        DMSToolsLogger.info('DMSTools: create_endpoint: Source Values: {0}'.format(str(source_vals)))
        DMSToolsLogger.info('DMSTools: create_endpoint: Target Values: {0}'.format(str(target_vals)))
      
      # Setup Parameters to create_endpoint
      
      # Source Endpoint Settings:
      if endpoint_type == 'source':
        DMSToolsLogger.info('DMSTools: create_endpoint (Source): Setting up Source Endpoint Parameters')
        endpoit_identifier = source_vals["EndpointIdentifier"]
        engine_name = source_vals["EngineName"]
        database_name = source_vals["DatabaseName"]
        ssl_mode = source_vals["SslMode"]
        kms_key_id = source_vals["KmsKeyId"]
        tags = source_vals["Tags"]
        if tags:
          tags = ast.literal_eval(tags)

        # Environment Spcific settings:
        # ExtraConnectionAttributes (Target Endpoint)
        # KmsKeyId
        # Tags
        # MicrosoftSQLServerSettings

        microsoft_sql_server_settings = source_vals["MicrosoftSQLServerSettings"]
        DMSToolsLogger.info('DMSTools: create_endpoint (Source) - MicrosoftSQLServerSettings: {0}'.format(str(microsoft_sql_server_settings)))
        port_number = microsoft_sql_server_settings["Port"]
        sql_database_name = microsoft_sql_server_settings["DatabaseName"]
        server_name = microsoft_sql_server_settings["ServerName"]
        secrets_manager_access_role_arn = microsoft_sql_server_settings["SecretsManagerAccessRoleArn"] 
        secrets_manager_secret_id = microsoft_sql_server_settings["SecretsManagerSecretId"]

        if not server_name:
          server_name = config.nonprod_sql_server_etl_restored
        
        if not port_number:
          port_number = config.nonprod_sql_server_port

        # Check Environment Specific Settings:

        if environment == 'dev':
          # Note: extra_connection_attributes - for Target Endpoints only
          # extra_connection_attributes = config.extra_connection_attributes_dev
          if kms_key_id == None:
            kms_key_id = config.kms_key_Id_dev

          if tags == None:
            tags = config.dms_endpoint_tags_dev
            
          if not secrets_manager_access_role_arn and not secrets_manager_secret_id:
            secrets_manager_access_role_arn = config.secrets_manager_access_role_arn_dev
            secrets_manager_secret_id = config.secrets_manager_secret_id_nonprod
          
          if not sql_database_name:
            sql_database_name = config.dev_database_name
  
        elif environment == 'qa':
          # Note: extra_connection_attributes - for Target Endpoints only
          # extra_connection_attributes = config.extra_connection_attributes_qa
          if kms_key_id == None:
            kms_key_id = config.kms_key_Id_qa

          if tags == None:
            tags = config.dms_endpoint_tags_qa
        
          if not secrets_manager_access_role_arn and not secrets_manager_secret_id:
            secrets_manager_access_role_arn = config.secrets_manager_access_role_arn_qa
            secrets_manager_secret_id = config.secrets_manager_secret_id_nonprod

          if not sql_database_name:
            sql_database_name = config.qa_database_name

        elif environment == 'staging':
          # Note: extra_connection_attributes - for Target Endpoints only
          # extra_connection_attributes = config.extra_connection_attributes_staging
          if kms_key_id == None:
            kms_key_id = config.kms_key_Id_staging

          if tags == None:
            tags = config.dms_endpoint_tags_staging
        
          if not secrets_manager_access_role_arn and not secrets_manager_secret_id:
            secrets_manager_access_role_arn = config.secrets_manager_access_role_arn_staging
            secrets_manager_secret_id = config.secrets_manager_secret_id_nonprod

          if not sql_database_name:
            sql_database_name = config.stg_database_name

        elif environment == 'prod':
          # Note: extra_connection_attributes - for Target Endpoints only
          # extra_connection_attributes = config.extra_connection_attributes_prod
          if kms_key_id == None:
            kms_key_id = config.kms_key_Id_prod

          if tags == None:
            tags = config.dms_endpoint_tags_prod
        
          if not secrets_manager_access_role_arn and not secrets_manager_secret_id:
            secrets_manager_access_role_arn = config.secrets_manager_access_role_arn_prod
            secrets_manager_secret_id = config.secrets_manager_secret_id_prod

          if not sql_database_name:
            sql_database_name = config.prod_database_name

        # Set up Microsoft SQL Server Settings
        microsoft_sql_server_settings = {"Port": port_number, "DatabaseName" : "" + sql_database_name + "", "ServerName": "" + server_name + "", "SecretsManagerAccessRoleArn": "" + secrets_manager_access_role_arn + "", "SecretsManagerSecretId": "" + secrets_manager_secret_id + ""}

        # Call DMS Create Endpoint
        if DMSToolsLogger.isEnabledFor(logging.DEBUG):
          # Note: extra_connection_attributes - for Target Endpoints only
          # DMSToolsLogger.debug('create_endpoint (Source): self.dmstools_client.create_endpoint(EndpointIdentifier={0}, EndpointType={1}, EngineName={2}, DatabaseName={3}, ExtraConnectionAttributes={4}, KmsKeyId={5}, Tags=tags, SslMode={6}, MicrosoftSQLServerSettings={7})'.format(endpoit_identifier, endpoint_type, engine_name, database_name, str(extra_connection_attributes), kms_key_id, ssl_mode, str(microsoft_sql_server_settings)))
          DMSToolsLogger.debug('DMSTools: create_endpoint (Source): self.dmstools_client.create_endpoint(EndpointIdentifier={0}, EndpointType={1}, EngineName={2}, DatabaseName={3}, KmsKeyId={4}, Tags={5}, SslMode={6}, MicrosoftSQLServerSettings={7})'.format(endpoit_identifier, endpoint_type, engine_name, database_name, kms_key_id, tags, ssl_mode, str(microsoft_sql_server_settings)))
        
        # Note: extra_connection_attributes - for Target Endpoints only
        # response = self.dmstools_client.create_endpoint(EndpointIdentifier=endpoit_identifier, EndpointType=endpoint_type, EngineName=engine_name, DatabaseName=database_name, ExtraConnectionAttributes=extra_connection_attributes, KmsKeyId=kms_key_id, Tags=tags, SslMode=ssl_mode, MicrosoftSQLServerSettings=microsoft_sql_server_settings)
        response = self.dmstools_client.create_endpoint(EndpointIdentifier=endpoit_identifier, EndpointType=endpoint_type, EngineName=engine_name, KmsKeyId=kms_key_id, Tags=tags, SslMode=ssl_mode, MicrosoftSQLServerSettings=microsoft_sql_server_settings)

      # End of Source Endpoint Settings

      # Target Endpoint Settings:
      if endpoint_type == 'target':
        DMSToolsLogger.info('DMSTools: create_endpoint (Target): Setting up target Endpoint Parameters')

        DMSToolsLogger.info('DMSTools: create_endpoint (Target): Calling dmstools create_endpoint()')
        # response = self.dmstools_client.create_endpoint(EndpointIdentifier=endpoit_identifier, EndpointType=endpoint_type, EngineName=engine_name, ServerName=server_name, Port=port, DatabaseName=database_name, ExtraConnectionAttributes=extra_connection_attributes, KmsKeyId=kms_key_id, Tags=tags, SslMode=ssl_mode, MicrosoftSQLServerSettings=microsoft_sql_server_settings)
        # For Debugging dmstools
        if DMSToolsLogger.isEnabledFor(logging.DEBUG):
          DMSToolsLogger.debug('DMSTools: self.dmstools_client.create_endpoint(EndpointIdentifier={0}, EndpointType={1}, EngineName={2}, DatabaseName={3}, ExtraConnectionAttributes={4}, KmsKeyId={5}, Tags={6}, SslMode={7}, MicrosoftSQLServerSettings={8}): '.format(endpoit_identifier, endpoint_type, engine_name, database_name, str(extra_connection_attributes), kms_key_id, str(tags), ssl_mode, str(microsoft_sql_server_settings)))

      # End of Target Endpoint Settings


      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: create_endpoint: DMSTools: Response: {0}'.format(str(response)))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Create Endpoint had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: create_endpoint().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: create_endpoint() Had some sort of error with DMS Client.')

    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response

  # ###################################################################################
  # Function: describe_endpoints
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.describe_endpoints
  def describe_endpoints(self, endpoint_arn):
    """
    Function: describe_endpoints
    Description: Describes a Replication Endpoint.
    Parameters: self: DMS_Tools class
                endpoint_arn: The Amazon Resource Name (ARN) of the AWS DMS resource that the pending maintenance action applies to.
    Return: ReplicationInstances (dict)
    """

    response = None # Default until we populate

    try:

      re_filters = "[{'Name': 'endpoint-arn', 'Values': ['" + endpoint_arn + "']}]"
      re_filters = ast.literal_eval(re_filters)
      response = self.dmstools_client.describe_endpoints(Filters=re_filters)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Describe Endpoint had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: describe_endpoints().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: describe_endpoints() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response

  # ###################################################################################
  # Function: test_replication_instance_connection
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.test_connection
  def test_replication_instance_connection(self, replication_instance_arn, endpoint_arn):
    """
    Function: test_replication_instance_connection
    Description: Test a Replication Instance Connection.
    Parameters: self: DMS_Tools class
                replication_instance_arn: The Amazon Resource Name (ARN) of the AWS DMS resource that the pending maintenance action applies to.
                endpoint_arn: The Amazon Resource Name (ARN) of the DMS Endpoint.
    Return: Connection (dict)
    """

    response = None # Default until we populate

    try:

      response = self.dmstools_client.test_connection(ReplicationInstanceArn=replication_instance_arn, EndpointArn=endpoint_arn)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Test Replication Instance Connection had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: test_connection().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: test_connection() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  # ###################################################################################
  # Function: create_replication_task
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.create_replication_task
  def create_replication_task(self, replication_task_identifier, source_endpoint_arn, target_endpoint_arn, replication_instance_arn, migration_type, database_Name, table_mappings, mapping_rules, task_tags, replication_task_settings):
    """
    Function: create_replication_task
    Description: Creates a Replication Task.
    Parameters: self: DMS_Tools class
                replication_task_identifier:  Name for the Replication Task.
                source_endpoint_arn: The Amazon Resource Name (ARN) of the DMS Source Endpoint.
                target_endpoint_arn: The Amazon Resource Name (ARN) of the DMS Target Endpoint.
                replication_instance_arn: The Amazon Resource Name (ARN) of the AWS DMS resource that the pending maintenance action applies to.
                migration_type: Type of Migration. (Options: 'full-load'|'cdc'|'full-load-and-cdc')
                database_Name: Name of SQL Server database to run Replication Task against.
                table_mappings: The table mappings for the task (JSON).
                mapping_rules: The table mapping rules file (JSON)
                task_tags: Tags for the DMS replication Task (list[dict]).
                replication_task_settings: Any optional Replication Task Settings like logging,
    Return: ReplicationTask (dict)
    """

    response = None # Default until we populate

    try:

      # For Debugging dmstools create_task parameters
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Paramaters Passed In: ')
        DMSToolsLogger.debug('DMSTools: Replication Instance Identifier: {0}'.format(replication_task_identifier))
        DMSToolsLogger.debug('DMSTools: Source Endpoint ARN: {0}'.format(source_endpoint_arn))
        DMSToolsLogger.debug('DMSTools: Target Endpoint ARN: {0}'.format(target_endpoint_arn))
        DMSToolsLogger.debug('DMSTools: Replication Instance ARN: {0}'.format(replication_instance_arn))
        DMSToolsLogger.debug('DMSTools: Migration Type: {0}'.format(migration_type))
        DMSToolsLogger.debug('DMSTools: Database Name: {0}'.format(database_Name))

        if table_mappings or table_mappings is not None:
          # table_mappings = ast.literal_eval(table_mappings)
          # DMSToolsLogger.debug('Table Mappings: {0}'.format(str(table_mappings)))
          DMSToolsLogger.debug('DMSTools: Table Mappings: {0}'.format(table_mappings))
        
        if task_tags and isinstance(task_tags, str):
          task_tags = ast.literal_eval(task_tags)
          DMSToolsLogger.debug('Tags: {0}'.format(str(task_tags)))

        if replication_task_settings and replication_task_settings is not None and isinstance(replication_task_settings, str):
          # replication_task_settings = ast.literal_eval(replication_task_settings)
          # DMSToolsLogger.debug('Replication Task Settings: {0}'.format(str(replication_task_settings)))
          DMSToolsLogger.debug('DMSTools: Replication Task Settings: {0}'.format(replication_task_settings))
          


      DMSToolsLogger.info('DMSTools: create_replication_task() - Tags: {0}'.format(task_tags))
      if isinstance(task_tags, str):
        DMSToolsLogger.info('DMSTools: Converting Tags from string to list')
        task_tags = ast.literal_eval(task_tags)

      if not table_mappings or table_mappings is None:
        DMSToolsLogger.error('DMSTools: No Table Mappings passed in for Database Name: {0}'.format(database_Name))

      if not isinstance(table_mappings, str):
        table_mappings = json.dumps(table_mappings)

      if not table_mappings or table_mappings is None:
        DMSToolsLogger.error('DMSTools: Create Replication Task: No Table Mappings found.')
      else:
        DMSToolsLogger.info('DMSTools: Table Mappings used: {0}'.format(table_mappings))
      
      
      # replication_instance_arn comes from: create_replication_instance() Response: ReplicationInstance.ReplicationInstanceArn
      DMSToolsLogger.info('DMSTools: Creating Replication Task: {0}'.format(replication_task_identifier))
      if replication_task_settings and replication_task_settings is not None:
        DMSToolsLogger.info('DMSTools: Creating Replication Task with Replication Task Settings')
        DMSToolsLogger.info('DMSTools: Creating Replication Task: response = self.dmstools_client.create_replication_task(ReplicationTaskIdentifier={0}, SourceEndpointArn={1}, TargetEndpointArn={2}, ReplicationInstanceArn={3}, MigrationType={4}, TableMappings={5}, Tags={6}, ReplicationTaskSettings={7})'.format(replication_task_identifier,source_endpoint_arn,target_endpoint_arn,replication_instance_arn,migration_type,table_mappings,task_tags,replication_task_settings))
        response = self.dmstools_client.create_replication_task(ReplicationTaskIdentifier=replication_task_identifier, SourceEndpointArn=source_endpoint_arn, TargetEndpointArn=target_endpoint_arn, ReplicationInstanceArn=replication_instance_arn, MigrationType=migration_type, TableMappings=table_mappings, Tags=task_tags, ReplicationTaskSettings=replication_task_settings)
      else:
        DMSToolsLogger.info('DMSTools: Creating Replication Task with no Replication Task Settings')
        response = self.dmstools_client.create_replication_task(ReplicationTaskIdentifier=replication_task_identifier, SourceEndpointArn=source_endpoint_arn, TargetEndpointArn=target_endpoint_arn, ReplicationInstanceArn=replication_instance_arn, MigrationType=migration_type, TableMappings=table_mappings, Tags=task_tags)
                
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Create Replication Instance Task had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: create_replication_task().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: create_replication_task() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response

  # #########################################################
  # Function: get_replication_task_status
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.describe_replication_tasks
  def get_replication_task_status(self, replication_task_arn):
    """
    Function: get_replication_task_status
    Description: Gets the Replication Task Status
    Parameters: replication_task_arn: Replication Task ARN
    Return: status
    """
  
    try:
      
      DMSToolsLogger.info('Starting get_replication_task_status()')

      DMSToolsLogger.info('DMSTools: Replication Task ARN: {0}'.format(replication_task_arn))

      filter = [{'Name': 'replication-task-arn', 'Values': [replication_task_arn]},]
      DMSToolsLogger.info('DMSTools: filter: {0}'.format(str(filter)))

      response = self.dmstools_client.describe_replication_tasks(Filters=filter)
      if response is not None:
        DMSToolsLogger.info('DMSTools: Response: {0}'.format(str(response)))
  
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Get Replication Task Status had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: get_replication_task_status().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      if isinstance(ce, self.dmstools_client.exceptions.ResourceNotFoundFault):
        # Re-throw the original exception
        raise ce
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  # ###################################################################################
  # Function: start_replication_task
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.start_replication_task
  def start_replication_task(self, replication_task_arn, start_replication_task_type):
    """
    Function: start_replication_task
    Description: Start Replication Task.
    Parameters: self: DMS_Tools class
                replication_task_arn: The Amazon Resource Name (ARN) of the AWS DMS Replication Task.
                start_replication_task_type: (Options: 'start-replication'|'resume-processing'|'reload-target')
    Return: ReplicationTask (dict)
    """

    response = None # Default until we populate

    try:

      # For Debugging dmstools create_task parameters
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('Paramaters Passed In: ')
        DMSToolsLogger.debug('Replication Task ARN: {0}'.format(replication_task_arn))
        DMSToolsLogger.debug('Start Replication Task Type: {0}'.format(start_replication_task_type))

      # replication_instance_arn comes from: create_replication_instance() Response: ReplicationInstance.ReplicationInstanceArn
      DMSToolsLogger.info('DMSTools: Starting Replication Task: {0}'.format(replication_task_arn))
      response = self.dmstools_client.start_replication_task(ReplicationTaskArn=replication_task_arn, StartReplicationTaskType=start_replication_task_type)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Start Replication Task had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: start_replication_task().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))

      # If ce.response['Error']['Code'] == 'InvalidResourceStateFault' | Error Object: DatabaseMigrationService.Client.exceptions.InvalidResourceStateFault
      # ABORT! - DMS Not connected to endpoints
      if ce.response['Error']['Code'] == 'InvalidResourceStateFault':
        DMSToolsLogger.error('The DMSTools Start Replication Task cannot start it had an InvalidResourceStateFault - this usually means it could not connect to its endpoint(s).')
        raise ce
      else:
        raise Exception('DMSTools: start_replication_task() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response

  # ###################################################################################
  # Function: describe_replication_tasks
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.describe_replication_tasks
  def describe_replication_tasks(self, filter_name, filter_value):
    """
    Function: describe_replication_tasks
    Description: Returns information about replication tasks for the Replication instance.
    Parameters: self: DMS_Tools class
                filter_name: Filter name property for call to describe_replication_tasks()
                filter_value: Filter Value property for call to describe_replication_tasks()
    Return: ReplicationTask (dict)
    """

    response = None # Default until we populate

    try:

      # For Debugging dmstools create_task parameters
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('Paramaters Passed In: ')
        DMSToolsLogger.debug('DMSTools: Filter Name {0}, Filter Value {1}'.format(filter_name, filter_value))

      ri_filters = "[{'Name': '" + filter_name + "', 'Values': ['" + filter_value + "']}]"
      ri_filters = ast.literal_eval(ri_filters)
      response = self.dmstools_client.describe_replication_tasks(Filters=ri_filters)
      
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.info('DMSTools: Replication Task Info: {0}'.format(str(response)))

    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Describe Replication Tasks had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: describe_replication_tasks().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: describe_replication_tasks() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response

  # ###################################################################################
  # Function: describe_table_statistics
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.describe_table_statistics
  def describe_table_statistics(self, replication_task_arn, task_filters):
    """
    Function: describe_table_statistics
    Description: Describe Table Statistics for a Replication Task.
    Parameters: self: DMS_Tools class
                replication_task_arn: The Amazon Resource Name (ARN) of the AWS DMS Replication Task.
                task_filters (Optional): Any Task specific filters. Valid filter names: schema-name | table-name | table-state
    Return: TableStatistics (dict)
    """

    response = None # Default until we populate

    try:

      # For Debugging dmstools create_task parameters
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('Paramaters Passed In: ')
        if task_filters is not None:
          DMSToolsLogger.debug('Replication Task ARN: {0}, Task Filters {1}'.format(replication_task_arn, str(task_filters)))
        else:
          DMSToolsLogger.debug('Replication Task ARN: {0}'.format(replication_task_arn))

      if task_filters is not None:
        DMSToolsLogger.info('DMSTools: Describe Table Statistics for Replication Task: {0}, Task Filters {1}'.format(replication_task_arn, str(task_filters)))
        response = self.dmstools_client.describe_table_statistics(ReplicationTaskArn=replication_task_arn, Filters=task_filters)
      else:
        DMSToolsLogger.info('DMSTools: Describe Table Statistics for Replication Task: {0}'.format(replication_task_arn))
        response = self.dmstools_client.describe_table_statistics(ReplicationTaskArn=replication_task_arn)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Start Describe Table Stattistics had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: describe_table_statistics().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: describe_table_statistics() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response

# ###################################################################################
  # Function: delete_replication_task
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.delete_replication_task
  def delete_replication_task(self, replication_task_arn):
    """
    Function: delete_replication_task
    Description: Delete a Replication Task.
    Parameters: self: DMS_Tools class
                replication_task_arn: The Amazon Resource Name (ARN) of the AWS DMS Replication Task.
    Return: ReplicationTask (dict)
    """

    response = None # Default until we populate

    try:

      # For Debugging dmstools create_task parameters
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Paramaters Passed In: ')
        DMSToolsLogger.debug('DMSTools: Replication Task ARN: {0}'.format(replication_task_arn))

      # replication_instance_arn comes from: create_replication_instance() Response: ReplicationInstance.ReplicationInstanceArn
      DMSToolsLogger.info('DMSTools: Deleteing Replication Task: {0}'.format(replication_task_arn))
      response = self.dmstools_client.delete_replication_task(ReplicationTaskArn=replication_task_arn)
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Delete Replication Task had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: delete_replication_task().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: delete_replication_task() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  # ###################################################################################
  # Function: reload_tables
  # Reference:
  # https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dms.html#DatabaseMigrationService.Client.reload_tables
  def reload_tables(self, replication_task_arn, schema_name, table_name):
    """
    Function: reload_tables
    Description: Will initiate a Reload of a Table in a DMS Task.
    Parameters: self: DMS_Tools class
                replication_task_arn: The Amazon Resource Name (ARN) of the AWS DMS Replication Task.
                schema_name: The Name of the Database Schema.
                table_name: The Name of the Database Table to Reload.
    Return: ReplicationTaskArn (dict)
    """

    response = None # Default until we populate

    try:

      # For Debugging dmstools create_task parameters
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Paramaters Passed In: ')
        DMSToolsLogger.debug('DMSTools: Replication Task ARN: {0}, Schema Name: {1}, Table Name: {2}'.format(replication_task_arn,schema_name,table_name))

      tables_to_reload="[{'SchemaName': '" + schema_name + "', 'TableName': '" + table_name + "'}]"
      DMSToolsLogger.info('DMSTools: Tables to Reload: {0}'.format(tables_to_reload))
      tables_to_reload = ast.literal_eval(tables_to_reload)
      
      
      DMSToolsLogger.info('DMSTools: Relloading Table {0}.{1} for Replication Task: {2}'.format(schema_name, table_name, replication_task_arn))
      response = self.dmstools_client.reload_tables(ReplicationTaskArn=replication_task_arn, TablesToReload=tables_to_reload, ReloadOption='data-reload')
      
      # For Debugging dmstools
      if DMSToolsLogger.isEnabledFor(logging.DEBUG):
        DMSToolsLogger.debug('DMSTools: Response: {0}'.format(str(response)))
      
    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The DMSTools Reload Table had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: ClientError: reload_tables().')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: reload_tables() Had some sort of error with DMS Client.')
        
    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
  
  # ###################################################################################
  # Function: list_resource_tags
  def list_resource_tags(self, resource_arn):

    """
    Function: list_resource_tags
    Description: Gets a list of the Tags on a Resource.
    Parameters: self
    Return: The Tags of the Resource.
    """

    if resource_arn is None:
      raise ValueError("Resource ARN Can not be null")

    try:
      response = self.dmstools_client.list_tags_for_resource(resourceArn=resource_arn)
      DMSToolsLogger.info("DMSTools: Got TAGS for Resource")

    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The List Resource Tags had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error("DMSTools: list_resource_tags() Had some sort of error with DMS Client.")
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: list_resource_tags() Had some sort of error with DMS Client.')

    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response


  # ###################################################################################
  # Function: tag_resource
  def tag_resource(self, resource_arn, tags):

    """
    Function: tag_resource
    Description: Tag a Resource.
    Parameters: self
	            tags: tags to apply to a Resource
    Return: respone (dict)
    """

    if resource_arn is None:
      raise ValueError("Resource ARN Can not be null")

    try:
      response = self.dmstools_client.add_tags_to_resource(resourceArn=resource_arn, tags=tags)
      DMSToolsLogger.info("DMSTools: Tagged Resource")

    except botocore.exceptions.ClientError as ce:
      HasError = True
      DMSToolsLogger.error('The Tag Resource had an error. See the Error Code and Message for details.')
      DMSToolsLogger.error('DMSTools: tag_resource() Had some sort of error with DMS Client.')
      DMSToolsLogger.error('Error Code: {0}'.format(ce.response['Error']['Code']))
      DMSToolsLogger.error('Error Message: {0}'.format(ce.response['Error']['Message']))
      raise Exception('DMSTools: tag_resource() Had some sort of error with DMS Client.')

    except Exception as e:
      HasError = True
      DMSToolsLogger.error('We had some unforseen error!')
      DMSToolsLogger.error('Exception Information= ')
      DMSToolsLogger.error(str(e))
      DMSToolsLogger.error(sys.exc_info()[0])
      DMSToolsLogger.error(sys.exc_info()[1])
      DMSToolsLogger.error(sys.exc_info()[2])

    return response
