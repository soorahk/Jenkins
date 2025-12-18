import win32com.client as win32
import time
import os
from win32com.client import gencache

CANoe = win32.DispatchEx('CANoe.Application')
time.sleep(10)
workspace = os.getenv("WORKSPACE")
cfg_path = os.path.join(workspace , "ACC_RBS", "ACC_RBS", "pyrbs.cfg")
CANoe.Open(cfg_path)
time.sleep(3)

testConfigName = 'Automataed_tests_vt'
testUnitsFolder = os.path.join(workspace, "vTEST_Project", "vTEST_Project", "ACC_Testing")

canoeModule = gencache.EnsureModule('{7F31DEB0-5BCC-11D3-8562-00105A3E017B}',0X0 , 1, 54)
testUnitsPaths = [ os.path.join(testUnitsFolder,  file )
             for file in os.listdir(testUnitsFolder)
             if file.endswith('.vtuexe')
             ]
testConfigurations = CANoe.Configuration.TestConfigurations
testConfiguration = testConfigurations.Add()
testConfiguration.Name = testConfigName
testunits = canoeModule.ITestUnits2(testConfiguration.TestUnits)

for testunitPath in testUnitsPaths:
    testunits.Add(testunitPath)

CANoe.Measurement.Start()
time.sleep(5)
testConfiguration.Start()
time.sleep(10)
CANoe.Measurement.Stop()

time.sleep(1)

# Open the test report file
report_file_path = os.path.join(workspace,"ACC_RBS","ACC_RBS" "report.vtestreport")
if os.path.exists(report_file_path):
    print(f"Opening report file: {report_file_path}")
    os.startfile(report_file_path)
else:
    print(f"Report file not found: {report_file_path}")