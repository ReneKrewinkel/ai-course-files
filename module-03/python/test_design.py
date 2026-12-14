import unittest
from document_state import can_transition
from permissions import has_permission
class DesignTests(unittest.TestCase):
    def test_lifecycle(self):
        self.assertTrue(can_transition('uploaded','indexing'))
        self.assertFalse(can_transition('uploaded','indexed'))
        self.assertFalse(can_transition('deleted','indexing'))
        self.assertFalse(can_transition('unknown','indexed'))
    def test_permissions(self):
        self.assertFalse(has_permission('employee','documents:delete'))
        self.assertTrue(has_permission('admin','documents:delete'))
        self.assertFalse(has_permission('unknown','questions:create'))
if __name__=='__main__': unittest.main()
