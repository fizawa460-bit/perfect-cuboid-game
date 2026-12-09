import pickle,sys
d=pickle.load(open('cov_121233_all.pkl','rb')); d['covers']=[d['covers'][3050]]
pickle.dump(d,open('cov_121233_one.pkl','wb'))
