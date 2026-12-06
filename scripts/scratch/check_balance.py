# Let's inspect the page break options
css_rules = '''
    h2 {
      page-break-after: avoid;
      break-after: avoid;
    }
    .experience-item {
      page-break-inside: avoid;
      break-inside: avoid;
    }
'''
print("Checking layout balance")
