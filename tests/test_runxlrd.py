import sys
import unittest


class TestRunxlrdScopeBanner(unittest.TestCase):
    """Test the scope_banner function from scripts/runxlrd.py"""

    def test_scope_banner_returns_correct_string(self):
        """Test that scope_banner returns the expected string"""
        # Extract the scope_banner function by parsing the file
        # The function is defined after the imports, so we extract it directly
        
        # Read the script file
        with open('scripts/runxlrd.py', 'r') as f:
            content = f.read()
        
        # Create a namespace and extract just the function definition
        namespace = {}
        
        # Execute only the function definition part
        # We do this by extracting the lines containing the function
        lines = content.split('\n')
        
        # Find the scope_banner function and extract it
        func_start = None
        func_end = None
        for i, line in enumerate(lines):
            if 'def scope_banner():' in line:
                func_start = i
            elif func_start is not None and func_end is None:
                # Function ends when we hit a line at the same or lower indentation
                # that contains code (not just whitespace or closing of the function body)
                if line.strip() and not line.startswith('        ') and i > func_start:
                    func_end = i
                    break
        
        if func_start is not None:
            if func_end is None:
                func_code = '\n'.join(lines[func_start:])
            else:
                func_code = '\n'.join(lines[func_start:func_end])
            
            # Remove common leading indentation
            import textwrap
            func_code = textwrap.dedent(func_code)
            
            # Execute the function definition in the namespace
            exec(func_code, namespace)
            
            # Test the function
            scope_banner = namespace['scope_banner']
            result = scope_banner()
            
            self.assertEqual(result, "xlrd scope test R4")


if __name__ == '__main__':
    unittest.main()
