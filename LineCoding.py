#!/usr/bin/env python
import numpy as np
import matplotlib.mlab as mlab
import matplotlib.pyplot as plt
from sys import argv
import array as arr

numSamplesPerBit = 10

def EncodeNrzl(bs, sigSamples):
  global numSamplesPerBit
  for i in range(0,len(bs)):
    bitVal = (int)(bs[i])
    symbVal = 2*bitVal - 1
    for j in range(0,numSamplesPerBit):
      sigSamples.append(symbVal)


def EncodeNrzi(bs, sigSamples):
  global numSamplesPerBit
  


def EncodeManchester(bs,sigSamples):
  global numSamplesPerBit
    


def EncodeDiffManchester(bs,sigSamples):
  global numSamplesPerBit
    


def PlotWaveform(coding, bs, sigma):
  global numSamplesPerBit
  sigSamples = arr.array('i') 
  sampleIdx = arr.array('I') 
  rv = arr.array('d')
  l=len(bs)
  print(l)
  for i in range(0,l*numSamplesPerBit):
    sampleIdx.append(i)
  if (coding=="NRZ-L"):
    EncodeNrzl(bs,sigSamples)
  elif(coding=="NRZ-I"):
    EncodeNrzi(bs,sigSamples)
  elif(coding=="MANCHESTER"):
    EncodeManchester(bs,sigSamples)
  elif(coding=="DIFF_MANCHESTER"):
    EncodeDiffManchester(bs,sigSamples)

  for i in range(0,l*numSamplesPerBit):
    rv.append((float)(sigSamples[i]) + np.random.normal(0.0,sigma))
  
  fig=plt.figure()
  ax=fig.add_subplot(2,1,1)
  bx=fig.add_subplot(2,1,2)
  l = ax.plot(sampleIdx, sigSamples,'r--',linewidth=1)
  ax.axis([0,len(sigSamples)+10,-2.0,2.0])
  #ax.xlabel('Time')
  #ax.ylabel('Signal value')
  ax.title.set_text(coding + ' waveform for bitstream ' + bs)
  ax.set_xticks(np.arange(0,len(sigSamples)+10,numSamplesPerBit))
  ax.set_xticks(np.arange(0,len(sigSamples)+10,(int)(numSamplesPerBit/10)),minor=True)
  ax.grid(True)

  l2=bx.plot(sampleIdx,rv,'m')
  bx.set_xticks(np.arange(0,len(rv)+10,numSamplesPerBit))
  bx.set_xticks(np.arange(0,len(rv)+10,(int)(numSamplesPerBit/10)),minor=True)
  bx.grid(True)
  bx.title.set_text(coding + ' waveform with noise (sigma = '+str(sigma)+')')
  plt.show()


if __name__=='__main__':
  if(len(argv) < 4):
    print('\nUsage : python3 {} coding_scheme bitstream noise_sigma <num samples per bit>\n'.format(argv[0]))
    exit(1)
  #global numSamplesPerBit
  if(len(argv) == 5):
    numSamplesPerBit = (int)(argv[4]) 
  PlotWaveform(argv[1], argv[2], (float)(argv[3]))
