import time, hou
SP = r'C:\Users\jhalsey\AppData\Local\Temp\claude\99a78ad794580d14\fe9cf6a1-6e03-4e16-b4f6-8d45405c512f\scratchpad'
TOOLS = ['AB::TrashCanGenerator::2.0', 'AB::MailBoxGenerator::2.0', 'AB::ElectricBoxGenerator::2.0', 'AB::BusStopGenerator::2.0',
         'AB::FireHydrantGenerator::2.0', 'AB::HardwareMaker::2.0', 'AB::DoorHardware::2.0', 'AB::SignPlate::1.0', 'AB::SignLibrary::1.0',
         'AB::WindowsCreateCopies::2.0', 'AB::DoorsCreateCopies::1.2', 'AB::StreetSignGenerator::3.0', 'AB::UtilityPoleGenerator::3.0',
         'AB::StreetLightGenerator::2.2', 'AB::DoorGenerator::4.0', 'AB::WindowGenerator::3.1', 'AB::HighwaySignGenerator::5.0']
src = open(SP + r'\ab_sweep.py').read()
t0 = time.time(); summary = []
S = getattr(hou.session, 'sweep', {})
for t in TOOLS:
    st = S.get(t)
    if st and st['i'] >= len(st['queue']):
        continue
    left = 20 - (time.time() - t0)
    if left < 3:
        break
    ns = {'SWEEP_TOOL': t, 'SWEEP_BUDGET': left - 2, 'SWEEP_OUT': SP + r'\sweep_results.json'}
    exec(src, ns)
    r = ns['_result']
    summary.append((r['tool'], r['i'], r['total'], r['ran'], r['fails'], r['maxsec'], r['done']))
    S = hou.session.sweep
remaining = [t.split('::')[1] for t in TOOLS if t not in S or S[t]['i'] < len(S[t]['queue'])]
_result = {'progress': summary, 'remaining': remaining}
