"""Topic 16 learner API. Copy this to a separate working folder.
Use test_solutions.py there with this file renamed solutions.py.
Do not overwrite the repository reference unless working in your own copy.
"""
def schedule(jobs, policy='FCFS', quantum=2):
    """Return (name,start,end) slices using the declared lab conventions."""
    raise NotImplementedError

def metrics(jobs, trace):
    """Return completion/turnaround/waiting per job; single CPU burst."""
    raise NotImplementedError

def page_address(address, page_size, table):
    raise NotImplementedError

def segment_address(segment, offset, table):
    raise NotImplementedError

def replace_pages(references, frames, policy='FIFO'):
    """Return (faults, log); log rows are (page,hit,resident tuple)."""
    raise NotImplementedError

def tokens(source):
    """Return toy-language lexemes, rejecting an unrecognised character."""
    raise NotImplementedError

def valid_name(text):
    """Recognise the finite-alphabet recursive identifier grammar."""
    raise NotImplementedError

def rpn(expression):
    """Evaluate a safe numeric stack language, never Python eval."""
    raise NotImplementedError
  
