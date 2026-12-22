import subprocess, sys
src = open('build.py').read()
T = {
 'merah': {'#B5753E':'#E3263F','#7A4220':'#9E0E22','#3A1D0E':'#1C0407','#2E1608':'#1C0407','#5A2E12':'#5E0712',
   '#9A5A2A':'#C8102E','#B4581E':'#C8102E','#EFDDC4':'#F3DADD','#E3C9A6':'#E8B9BF','#FFF8EE':'#FFFFFF',
   '#FBE3B4':'#FFE9A8','#E9A04E':'#F2B21B','#D9923F':'#E0A317','#E9B06A':'#F2C04A','#F2C27A':'#FFD15C','#F8DDB2':'#FFE7B0','#E8D3B5':'#F5D9DC','#FFF1D6':'#FFF6D8'},
 'biru': {'#B5753E':'#3B63C9','#7A4220':'#16307A','#3A1D0E':'#060C26','#2E1608':'#0B1640','#5A2E12':'#0B1640',
   '#9A5A2A':'#1E3A8A','#B4581E':'#1E3A8A','#EFDDC4':'#DCE3F3','#E3C9A6':'#B9C6E8','#FFF8EE':'#FFFFFF',
   '#FBE3B4':'#FFE9A8','#E9A04E':'#F2B21B','#D9923F':'#E0A317','#E9B06A':'#F2C04A','#F2C27A':'#FFD15C','#F8DDB2':'#FFE7B0','#E8D3B5':'#D6DEF2','#FFF1D6':'#FFF6D8'},
}
for name, m in T.items():
    s = src
    for a, b in m.items(): s = s.replace(a, b)
    s = s.replace("'p-01.html'", f"'p-{name}.html'")
    exec(compile(s, 'b', 'exec'), {'__file__': __file__, '__name__': 'x'})
