# Expected steady-state flows for Space Age QM3, by quality (normal to legendary).
# Pool ingredients across crafts. Every ingredient returns in the same expected
# proportions, so track recipe equivalents. Assume no speed beacons.
def roll(inputs,q):
    out=[0.]*5
    for i,x in enumerate(inputs):
        for j in range(i,4):
            p=q if i==j else .1
            out[j]+=x*(1-p)
            x*=p
        out[4]+=x
    return out

def run(craft,recycle,minimum=0):
    feed=[10000,0,0,0,0]
    crafts=recycled=legend=0
    while sum(feed)>1e-10:
        crafts+=sum(feed)
        products=roll([1.5*x for x in feed],craft)
        if not recycled: direct=products[4]
        legend+=products[4]
        rejects=[x if minimum<=i<4 else 0 for i,x in enumerate(products)]
        recycled+=sum(rejects)
        feed=roll([x*.25 for x in rejects],recycle)
    # Same machine quality: 60/(2*.75) seconds per plant craft,
    # (60/16)/(.5*.8) seconds per recycler operation (normal buildings).
    cost=(crafts+recycled*9.375/40)/10000
    print(f'{craft=} {recycle=} {minimum=} {direct=:.4f} {legend=:.4f} gain={legend/direct:.2f}x {crafts=:.1f} {recycled=:.1f} machine_time={cost:.3f}x per_machine={legend/direct/cost:.2f}x')
for q in [.025,.062,.0625]:
    for minimum in [0,1,2,3]: run(5*q,4*q,minimum)
    run(5*q,0)
