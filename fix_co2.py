
import os
import subprocess

sql = "INSERT INTO sys_config (config_name, config_key, config_value, config_type, create_by, create_time, remark) SELECT 'CO2 Factor', 'sys.factor.carbonEmission', '0.997', 'Y', 'admin', NOW(), 'Default value' FROM DUAL WHERE NOT EXISTS (SELECT 1 FROM sys_config WHERE config_key = 'sys.factor.carbonEmission');"

cmd = f'docker exec -i zhitan-pv-develop10-mysql-1 mysql -u root -proot pv_admin -e "{sql}"'
print(f"Executing: {cmd}")
subprocess.run(cmd, shell=True)
