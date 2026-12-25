// 引数：入力画像, 出力の頭（_1auto / _2refine / _3decon が付く）
function s(x){return stringIDToTypeID(x);}
function sel(){var d=new ActionDescriptor(); d.putBoolean(s("sampleAllLayers"),false); executeAction(s("autoCutout"),d,DialogModes.NO);}
function edge(doc,decon,out){
  var r=new ActionDescriptor();
  r.putBoolean(s("refineEdgeAutoRadius"),true);
  r.putUnitDouble(s("refineEdgeBorderRadius"),s("pixelsUnit"),Math.round(doc.width.as("px")/35));
  r.putInteger(s("refineEdgeSmooth"),0);
  r.putUnitDouble(s("refineEdgeFeatherRadius"),s("pixelsUnit"),0);
  r.putUnitDouble(s("refineEdgeContrast"),s("percentUnit"),0);
  r.putUnitDouble(s("refineEdgeChoke"),s("percentUnit"),0);
  r.putBoolean(s("refineEdgeDecontaminate"),decon);
  if(decon) r.putUnitDouble(s("refineEdgeDeconAmount"),s("percentUnit"),100);
  r.putEnumerated(s("refineEdgeOutput"),s("refineEdgeOutput"),s(out));
  executeAction(s("refineSelectionEdge"),r,DialogModes.NO);
}
function mask(){
  var m=new ActionDescriptor(); m.putClass(s("new"),s("channel"));
  var ref=new ActionReference(); ref.putEnumerated(s("channel"),s("channel"),s("mask")); m.putReference(s("at"),ref);
  m.putEnumerated(s("using"),s("userMaskEnabled"),s("revealSelection")); executeAction(s("make"),m,DialogModes.NO);
}
function one(inp,out,mode){
  var log=mode+": ",doc=null;
  try{
    doc=app.open(new File(inp)); doc.activeLayer.isBackgroundLayer=false;
    var t=new Date(); sel(); log+="select "+((new Date()-t)/1000)+"s ";
    t=new Date();
    if(mode=="1auto") mask();
    if(mode=="2refine"){edge(doc,false,"selectionOutputToSelection"); mask();}
    if(mode=="3decon"){edge(doc,true,"selectionOutputToNewLayer");
      for(var i=0;i<doc.artLayers.length;i++) if(doc.artLayers[i]!=doc.activeLayer) doc.artLayers[i].visible=false;}
    log+="edge "+((new Date()-t)/1000)+"s layers "+doc.artLayers.length+" ["+doc.activeLayer.name+"] ";
    doc.saveAs(new File(out+"_"+mode+".psd"),new PhotoshopSaveOptions(),true);
    doc.saveAs(new File(out+"_"+mode+".png"),new PNGSaveOptions(),true); log+="saved";
  }catch(e){log+="NG "+e.message+" line "+e.line;}
  finally{if(doc)doc.close(SaveOptions.DONOTSAVECHANGES);}
  return log;
}
var old=app.displayDialogs; app.displayDialogs=DialogModes.NO; var res="";
try{ res=one(arguments[0],arguments[1],arguments[2]); } finally{ app.displayDialogs=old; }
res;
