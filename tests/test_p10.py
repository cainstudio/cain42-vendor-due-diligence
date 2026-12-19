from vendordd.p10_rules import evaluate_vendor

def good():
    return {"vendor":"Acme","refusals":0,"evidence":{"authority":{"documented":True,"delegation_chain":True,"revocation":True},"evidence":{"signed":True,"offline_verifier":True,"retention":365},"containment":{"kill_switch":True,"quarantine":True,"blast_radius":True},"memory":{"shared_governed":True,"no_authority":True,"tenant_isolation":True},"exit":{"data_export":True,"key_rotation":True}}}

def test_approve():
    assert evaluate_vendor(good())['verdict']=='APPROVE'

def test_reject_on_critical():
    s=good(); s['evidence']['containment']['kill_switch']=False
    r=evaluate_vendor(s); assert r['verdict']=='REJECT' and 'containment.kill_switch' in r['extra']['critical_gaps']
