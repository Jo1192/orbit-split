from orbit_split import split, validate_stellar_address
def test_exact(): assert split(10000000,[5000,3000,2000])==[5000000,3000000,2000000]
def test_remainder(): assert sum(split(100,[3333,3333,3334]))==100
def test_one_stroop(): assert split(1,[5000,5000])==[1,0]
def test_zero(): assert split(0,[10000])==[0]
def test_bad_weights():
    try: split(100,[5000]); assert False
    except ValueError: pass
def test_address(): assert validate_stellar_address('G'+'A'*55) and not validate_stellar_address('x')
if __name__=='__main__':
    for n,f in sorted(globals().items()):
        if n.startswith('test_'): f(); print(n,'PASS')
