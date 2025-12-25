import unittest
import Test1
class TestCase1(unittest.TestCase):
    def setUp(self):
        self.response = Test1()
        
        

    def LaunchAndValidate(self):
        self.assertEqual(self.response,"Logged In Successfully")
        

if __name__ == "__main__":
    unittest.main()