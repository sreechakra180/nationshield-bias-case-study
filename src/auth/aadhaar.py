import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from data.db import Database

class AadhaarVerifier:
    """Mock Aadhaar verification system"""
    
    def __init__(self):
        self.db = Database()
    
    def verify(self, aadhaar_id):
        """
        Verify an Aadhaar ID against the mock database
        
        Args:
            aadhaar_id (str): The Aadhaar ID to verify
            
        Returns:
            tuple: (is_verified, user_data)
        """
        is_verified, user_data = self.db.verify_aadhaar(aadhaar_id)
        
        if is_verified and user_data:
            return True, {
                'id': user_data[0],
                'aadhaar_id': user_data[1],
                'name': user_data[2],
                'dob': user_data[3],
                'address': user_data[4],
                'phone': user_data[5],
                'is_citizen': user_data[6]
            }
        
        return False, None
    
    def get_user_details(self, aadhaar_id):
        """
        Get user details from Aadhaar ID
        
        Args:
            aadhaar_id (str): The Aadhaar ID
            
        Returns:
            dict: User details or None if not found
        """
        return self.db.get_user_by_aadhaar(aadhaar_id)