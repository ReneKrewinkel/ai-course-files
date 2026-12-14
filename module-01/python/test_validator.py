from validator import is_valid_result
assert is_valid_result(dict(title='API',explanation='Uitleg',example='Voorbeeld',level='beginner'))
assert not is_valid_result({'title':'API'})
assert not is_valid_result(None)
print('Tests geslaagd')
