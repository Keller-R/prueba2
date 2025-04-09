import oracledb

dsn_tns = oracledb.makedsn('localhost', '1521', service_name='XEPDB1')
connection = oracledb.connect(user='system', password='12345', dsn=dsn_tns)
print("Conexión exitosa")
connection.close()