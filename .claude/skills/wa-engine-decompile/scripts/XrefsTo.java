// -postScript XrefsTo.java <outFile> <addr>...  lists functions referencing each address (+access type)
import ghidra.app.script.GhidraScript;
import ghidra.program.model.symbol.*;
import ghidra.program.model.listing.*;
import java.io.*;
public class XrefsTo extends GhidraScript {
  public void run() throws Exception {
    String[] a=getScriptArgs(); PrintWriter w=new PrintWriter(new FileWriter(a[0]));
    FunctionManager fm=currentProgram.getFunctionManager();
    for (int i=1;i<a.length;i++){ w.println("== "+a[i]);
      for (Reference r: currentProgram.getReferenceManager().getReferencesTo(toAddr(a[i]))){
        Function f=fm.getFunctionContaining(r.getFromAddress());
        w.println("  "+r.getFromAddress()+" "+r.getReferenceType()+" "+(f==null?"-":f.getName(true)+"@"+f.getEntryPoint()));}}
    w.close();
  }
}
