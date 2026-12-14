def is_valid_result(r):
    return (isinstance(r, dict) and set(r) == {'title','explanation','example','level'}
            and all(isinstance(r[k], str) and r[k].strip() for k in ('title','explanation','example'))
            and r['level'] in ['beginner','intermediate','advanced'])
