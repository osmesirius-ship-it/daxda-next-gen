using UnityEngine;
using System.Collections;

using MakingThings;

public class micInputScript : MonoBehaviour {

	public Osc myOsc;
	public UdpPacket myUDPPacket;

	public Transform upperLipRight;
	public Transform upperLipLeft;
	public Transform upperLip;
	public Transform lowerLip;
	public Transform lowerLipLeft;
	public Transform lowerLipRight;
	
	Vector3 upperLipBaseRight;
	Vector3 upperLipBaseLeft;
	Vector3 upperLipBase;
	Vector3 lowerLipBase;
	Vector3 lowerLipBaseLeft;
	Vector3 lowerLipBaseRight;
	
	public float micIn;
	public float factor;
	public float cutOff=1.0f;
	
	static micInputScript myself;
	
	//thanks to kjauslin for clearing up how to destroy the OSC thread!
	~micInputScript(){
        
		if (myOsc != null)
            myOsc.Cancel();

        myOsc = null;
        System.GC.Collect();
    }

	
	// Use this for initialization
	void Start () {
	
		myself=this;
		micIn=0.0f;
		
		myUDPPacket = new MakingThings.UdpPacket();
		myUDPPacket.RemoteHostName = "127.0.0.1";
        myUDPPacket.RemotePort = 31840 + 1;
		myUDPPacket.Open();
        myOsc = new MakingThings.Osc(myUDPPacket);
		myOsc.SetAllMessageHandler(OscCallback);

		upperLipBaseRight=upperLipRight.localPosition;
		upperLipBaseLeft=upperLipLeft.localPosition;
		upperLipBase=upperLip.localPosition;
		lowerLipBase=lowerLip.localPosition;
		lowerLipBaseLeft=lowerLipLeft.localPosition;
		lowerLipBaseRight=lowerLipRight.localPosition;

	}
	
	// Update is called once per frame
	void Update () {
		
		
	
	}
	
	void LateUpdate(){
	
	Vector3 myPos=lowerLipBase;
	myPos.x+=micIn * factor;
	lowerLip.localPosition=myPos;

	myPos=lowerLipBaseLeft;
	myPos.x+=micIn * factor * 0.25f;
	lowerLipLeft.localPosition=myPos;

	myPos=lowerLipBaseRight;
	myPos.x+=micIn * factor * 0.25f;
	lowerLipRight.localPosition=myPos;
	
	myPos=upperLipBase;
	myPos.x-=micIn * factor * 0.5f;
	upperLip.localPosition=myPos;

	myPos=upperLipBaseLeft;
	myPos.x-=micIn * factor * 0.125f;
	upperLipLeft.localPosition=myPos;

	myPos=upperLipBaseRight;
	myPos.x-=micIn * factor * 0.125f;
	upperLipRight.localPosition=myPos;
	}
	
	public static void OscCallback ( OscMessage oscM ){
	
		myself.micIn= (float)oscM.Values[0];
		if (myself.micIn>myself.cutOff)
			myself.micIn=myself.cutOff;
	}
	
	void OnDisable(){
		myOsc.Cancel();
		myOsc=null;
	}
}
