using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class RobotVisualizer : MonoBehaviour
{
    public string robotName = "simple_humanoid";
    private Transform robotTransform;

    // Robot joint references for visualization
    public Transform torso;
    public Transform head;
    public Transform leftUpperArm;
    public Transform leftLowerArm;
    public Transform rightUpperArm;
    public Transform rightLowerArm;
    public Transform leftUpperLeg;
    public Transform leftLowerLeg;
    public Transform rightUpperLeg;
    public Transform rightLowerLeg;

    // ROS connection variables
    private float updateRate = 0.05f; // Update every 50ms
    private float lastUpdateTime = 0f;

    void Start()
    {
        InitializeRobot();
        StartCoroutine(UpdateRobotPosition());
    }

    void InitializeRobot()
    {
        // Create robot hierarchy if it doesn't exist
        if (torso == null)
        {
            // Create a basic humanoid structure for visualization
            robotTransform = new GameObject(robotName).transform;
            torso = CreateLimb("torso", Vector3.zero, Vector3.one * 0.3f, Color.white);
            head = CreateLimb("head", Vector3.up * 0.3f, Vector3.one * 0.1f, Color.yellow);
            leftUpperArm = CreateLimb("left_upper_arm", Vector3.left * 0.2f + Vector3.up * 0.1f, new Vector3(0.05f, 0.15f, 0.05f), Color.red);
            leftLowerArm = CreateLimb("left_lower_arm", Vector3.left * 0.2f + Vector3.up * -0.2f, new Vector3(0.05f, 0.15f, 0.05f), Color.red);
            rightUpperArm = CreateLimb("right_upper_arm", Vector3.right * 0.2f + Vector3.up * 0.1f, new Vector3(0.05f, 0.15f, 0.05f), Color.red);
            rightLowerArm = CreateLimb("right_lower_arm", Vector3.right * 0.2f + Vector3.up * -0.2f, new Vector3(0.05f, 0.15f, 0.05f), Color.red);
            leftUpperLeg = CreateLimb("left_upper_leg", Vector3.left * 0.05f + Vector3.down * 0.2f, new Vector3(0.06f, 0.2f, 0.06f), Color.green);
            leftLowerLeg = CreateLimb("left_lower_leg", Vector3.left * 0.05f + Vector3.down * 0.6f, new Vector3(0.06f, 0.2f, 0.06f), Color.green);
            rightUpperLeg = CreateLimb("right_upper_leg", Vector3.right * 0.05f + Vector3.down * 0.2f, new Vector3(0.06f, 0.2f, 0.06f), Color.green);
            rightLowerLeg = CreateLimb("right_lower_leg", Vector3.right * 0.05f + Vector3.down * 0.6f, new Vector3(0.06f, 0.2f, 0.06f), Color.green);

            // Set up parent-child relationships
            torso.SetParent(robotTransform);
            head.SetParent(torso);
            leftUpperArm.SetParent(torso);
            leftLowerArm.SetParent(leftUpperArm);
            rightUpperArm.SetParent(torso);
            rightLowerArm.SetParent(rightUpperArm);
            leftUpperLeg.SetParent(robotTransform);
            leftLowerLeg.SetParent(leftUpperLeg);
            rightUpperLeg.SetParent(robotTransform);
            rightLowerLeg.SetParent(rightUpperLeg);
        }
    }

    Transform CreateLimb(string name, Vector3 position, Vector3 scale, Color color)
    {
        GameObject limb = GameObject.CreatePrimitive(PrimitiveType.Capsule);
        limb.name = name;
        limb.transform.position = position;
        limb.transform.localScale = scale;

        // Apply color
        Renderer renderer = limb.GetComponent<Renderer>();
        if (renderer != null)
        {
            renderer.material.color = color;
        }

        // Remove collider since this is just for visualization
        Destroy(limb.GetComponent<Collider>());

        return limb.transform;
    }

    IEnumerator UpdateRobotPosition()
    {
        while (true)
        {
            // In a real implementation, this would fetch robot pose data from ROS
            // For this example, we'll simulate movement
            SimulateRobotMovement();

            yield return new WaitForSeconds(updateRate);
        }
    }

    void SimulateRobotMovement()
    {
        // Simulate some basic movement for visualization
        float time = Time.time;

        // Simple breathing motion for torso
        torso.localScale = Vector3.one * 0.3f + Vector3.one * 0.01f * Mathf.Sin(time * 2f);

        // Simple arm swinging motion
        leftUpperArm.localRotation = Quaternion.Euler(Mathf.Sin(time * 3f) * 10f, 0, 0);
        rightUpperArm.localRotation = Quaternion.Euler(Mathf.Sin(time * 3f + Mathf.PI) * 10f, 0, 0);

        // Simple leg movement
        leftUpperLeg.localRotation = Quaternion.Euler(Mathf.Sin(time * 2f) * 5f, 0, 0);
        rightUpperLeg.localRotation = Quaternion.Euler(Mathf.Sin(time * 2f + Mathf.PI) * 5f, 0, 0);
    }

    // Method to update robot position from ROS data (placeholder)
    public void UpdateRobotPose(Vector3 position, Quaternion rotation)
    {
        if (robotTransform != null)
        {
            robotTransform.position = position;
            robotTransform.rotation = rotation;
        }
    }

    // Method to update joint angles from ROS data (placeholder)
    public void UpdateJointAngles(Dictionary<string, float> jointAngles)
    {
        foreach (var joint in jointAngles)
        {
            Transform jointTransform = GetJointTransform(joint.Key);
            if (jointTransform != null)
            {
                // Apply rotation based on joint angle
                // This is a simplified example - in practice, you'd need to map joint names properly
                jointTransform.localRotation = Quaternion.Euler(0, 0, joint.Value * Mathf.Rad2Deg);
            }
        }
    }

    Transform GetJointTransform(string jointName)
    {
        switch (jointName)
        {
            case "torso":
                return torso;
            case "head":
                return head;
            case "left_upper_arm":
                return leftUpperArm;
            case "left_lower_arm":
                return leftLowerArm;
            case "right_upper_arm":
                return rightUpperArm;
            case "right_lower_arm":
                return rightLowerArm;
            case "left_upper_leg":
                return leftUpperLeg;
            case "left_lower_leg":
                return leftLowerLeg;
            case "right_upper_leg":
                return rightUpperLeg;
            case "right_lower_leg":
                return rightLowerLeg;
            default:
                return null;
        }
    }
}