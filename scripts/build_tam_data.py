import json,glob,sys,collections
D='/root/.claude/projects/-home-user-account-cleanup-segmentation/50fae0b0-a309-51df-bf9b-0e4839828d82/tool-results/'
files=['mcp-Salesforce-soqlQuery-1796818607509-1tlv8p.txt','mcp-Salesforce-soqlQuery-1796818674521-xwnheu.txt','mcp-Salesforce-soqlQuery-1796818680200-n3a1mz.txt','mcp-Salesforce-soqlQuery-1796818686108-vxfy95.txt','mcp-Salesforce-soqlQuery-1796818691431-vqa2tb.txt','mcp-Salesforce-soqlQuery-1796818696627-3s9qmz.txt']
recs=[]
for f in files: recs+=json.load(open(D+f))['records']
ids=[r['Id'] for r in recs]; assert len(ids)==len(set(ids))
def row(r):
  return {"id":r['Id'],"name":r['Name'],"web":r['Website'],"type":r['Type'],"country":r['BillingCountry'],"region":r['Account_Region__c'],
   "ind":r['Lyric_Industry__c'],"sub":r['Lyric_Sub_Industry__c'],"rev":r['AnnualRevenue'],"revsrc":r['Revenue_Data_Source__c'],
   "tier":r['Account_Tier__c'],"strat":r['Strategy__c'],"tam":r['TAM_Bucket__c'],"pid":r['ParentId'],"pname":(r['Parent'] or {}).get('Name'),
   "ptier":r['Parent_Tier__c'],"own":r['Account_Ownership_Type__c'],"tl":r['Target_List__c'],"llama":r['Has_LlamaSoft__c'],"opti":r['Has_Optilogic__c'],
   "mod":r['Modeling_Use_Cases__c'],"plan":r['Planning_Use_Cases__c'],"owner":(r['Owner'] or {}).get('Name'),"li":r['Linkedn_URL__c'],"gs":(r.get('Account_Growth_Strategist__r') or {}).get('Name')}
rows=[row(r) for r in recs]
out='/home/user/account-cleanup-segmentation/phase7/tam_app/data/accounts.json'
with open(out,'w') as f:
  f.write('[\n'+',\n'.join(json.dumps(x,separators=(',',':'),ensure_ascii=False) for x in rows)+'\n]\n')
print(len(rows))
for k in ['type','tier','strat','tam','region','revsrc','own','tl','ptier']:
  print(k,collections.Counter(x[k] for x in rows).most_common(15))
print('ind',len(set(x['ind'] for x in rows)),'sub',len(set(x['sub'] for x in rows)),'owners',len(set(x['owner'] for x in rows)))
print('withparent',sum(1 for x in rows if x['pid']), 'parent in set', sum(1 for x in rows if x['pid'] in set(ids)))
print('mod>0',sum(1 for x in rows if (x['mod'] or 0)>0),'plan>0',sum(1 for x in rows if (x['plan'] or 0)>0),'llama',sum(1 for x in rows if x['llama']),'opti',sum(1 for x in rows if x['opti']))
