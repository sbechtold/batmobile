from build import *
# Read the generated strip directly in STL order. Derive the first row
# from the retained count reported by check.py for the V171 source.
first=3078593
v=pts(records('out/V172-shell.stl')[first:first+169*N])[:,0].astype(float).reshape(169,N,3)
a=-v[:,:,0]
r=np.hypot(v[:,:,1],v[:,:,2]-17.9)
s=a[0]-a
rad=np.hypot(s[5:38]-.46,r[5:38]-r[0]-.10)
print("Cross-section edge radius across all 1024 sections",rad.min(),rad.max())
assert np.max(abs(rad-.46))<.00002
print("Seam setbacks at crown, sides and bottom",s[124,::256])
d=np.degrees(np.arccos(np.cos(np.arange(N)*2*np.pi/N)))
old=CS([0,35,60,75,90,120,150,180],[2.35,2.13,1.68,1.49,1.55,1.90,2.10,2.15],bc_type='clamped')(d)
print('Minimum rearward change vs V171 design',min(s[124]-old))
assert np.all(s[124]>old)
# The surface between the round and the leading shoulder of the groove
# should increase continuously in radius with no repeated ridges.
dr=np.diff(r[37:113],axis=0)
print('Smallest outward step before groove',dr.min())
assert dr.min()>-.00001
print('Maximum radial mismatch across reflected cap sections',abs(r[:125]-np.roll(r[:125,::-1],1,axis=1)).max())
