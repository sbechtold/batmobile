def save(name):
 mesh.GetPoints().Modified();mesh.Modified()
 wr=vtk.vtkSTLWriter();wr.SetFileTypeToBinary();wr.SetInputData(mesh);wr.SetFileName(str(D/name));assert wr.Write()
save('shell.stl');p[:,2]-=3
np.save(D/'vertices.npy',p);np.save(D/'index.npy',f)
save('Batmobile-V31-shell.stl')
