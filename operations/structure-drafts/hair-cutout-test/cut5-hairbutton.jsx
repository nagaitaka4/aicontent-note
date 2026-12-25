function sbw(decon,out,hair){
  var r=new ActionDescriptor();
  r.putEnumerated(s("presetKind"),s("presetKindType"),s("presetKindCustom"));
  r.putBoolean(s("smartBrushUseSmartRadius"),false);
  r.putUnitDouble(s("smartBrushRadius"),s("pixelsUnit"),0);
  r.putInteger(s("smartBrushSmooth"),0);
  r.putUnitDouble(s("smartBrushFeather"),s("pixelsUnit"),0);
  r.putUnitDouble(s("smartBrushContrast"),s("percentUnit"),0);
  r.putUnitDouble(s("smartBrushShiftEdge"),s("percentUnit"),0);
  r.putBoolean(s("sampleAllLayers"),false);
  r.putBoolean(s("smartBrushDecontaminate"),decon);
  if(decon) r.putUnitDouble(s("smartBrushDeconAmount"),s("percentUnit"),100);
  r.putBoolean(s("autoTrimap"),hair);
  r.putEnumerated(s("refineEdgeOutput"),s("refineEdgeOutput"),s(out));
  executeAction(s("smartBrushWorkspace"),r,DialogModes.NO);
}
// 引数：入力画像, 出力の頭（_1auto / _2refine / _3decon が付く）
function s(x){return stringIDToTypeID(x);}
function sel(){var d=new ActionDescriptor(); d.putBoolean(s("sampleAllLayers"),false); executeAction(s("autoCutout"),d,DialogModes.NO);}
function edge(doc,decon,out,hair){
  var r=new ActionDescriptor();
  r.putBoolean(s("refineEdgeAutoRadius"),true);
  r.putUnitDouble(s("refineEdgeBorderRadius"),s("pixelsUnit"),Math.round(doc.width.as("px")/35));
  r.putInteger(s("refineEdgeSmooth"),0);
  r.putUnitDouble(s("refineEdgeFeatherRadius"),s("pixelsUnit"),0);
  r.putUnitDouble(s("refineEdgeBorderContrast"),s("percentUnit"),0);
  r.putUnitDouble(s("refineEdgeChoke"),s("percentUnit"),0);
  r.putBoolean(s("refineEdgeDecontaminate"),decon);
  if(decon) r.putUnitDouble(s("refineEdgeDeconWeight"),s("percentUnit"),100);
  if(hair) r.putBoolean(s("autoTrimap"),true);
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
    if(mode=="9hairbtn"||mode=="t_wsnone"){sbw(false,"selectionOutputToSelection",mode=="9hairbtn"); mask();}
    if(mode=="10hairbtndecon"){sbw(true,"selectionOutputToNewLayer",true); for(var j=0;j<doc.artLayers.length;j++) if(doc.artLayers[j]!=doc.activeLayer) doc.artLayers[j].visible=false;}
    if(mode=="6hair"){edge(doc,false,"selectionOutputToSelection",true); mask();}
    if(mode=="7decon100"||mode=="8hairdecon"){edge(doc,true,"selectionOutputToNewLayer",mode=="8hairdecon");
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
