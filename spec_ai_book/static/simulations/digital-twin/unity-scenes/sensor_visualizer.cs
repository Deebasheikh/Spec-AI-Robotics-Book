using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class SensorVisualizer : MonoBehaviour
{
    public string robotName = "simple_humanoid";

    // Sensor visualization objects
    private GameObject lidarVisualization;
    private GameObject cameraVisualization;
    private GameObject imuVisualization;

    // Visualization parameters
    public float lidarRadius = 5.0f;
    public int lidarPoints = 36; // Number of rays to visualize
    public Color lidarColor = Color.red;

    public float cameraFOV = 60.0f;
    public float cameraRange = 10.0f;
    public Color cameraColor = Color.blue;

    public Color imuColor = Color.green;

    // ROS connection variables
    private float updateRate = 0.1f; // Update every 100ms
    private float lastUpdateTime = 0f;

    void Start()
    {
        InitializeSensorVisualizations();
        StartCoroutine(UpdateSensorData());
    }

    void InitializeSensorVisualizations()
    {
        // Create LiDAR visualization
        CreateLiDARVisualization();

        // Create Camera visualization
        CreateCameraVisualization();

        // Create IMU visualization
        CreateIMUVisualization();
    }

    void CreateLiDARVisualization()
    {
        lidarVisualization = new GameObject("LiDAR_Visualization");
        lidarVisualization.transform.SetParent(transform);

        // Create visual representations for LiDAR rays
        for (int i = 0; i < lidarPoints; i++)
        {
            GameObject ray = new GameObject($"LiDAR_Ray_{i}");
            ray.transform.SetParent(lidarVisualization.transform);

            // Add line renderer for each ray
            LineRenderer lineRenderer = ray.AddComponent<LineRenderer>();
            lineRenderer.material = new Material(Shader.Find("Sprites/Default"));
            lineRenderer.color = lidarColor;
            lineRenderer.startWidth = 0.02f;
            lineRenderer.endWidth = 0.02f;
            lineRenderer.positionCount = 2;

            // Set initial positions
            float angle = (2 * Mathf.PI * i) / lidarPoints;
            Vector3 direction = new Vector3(Mathf.Cos(angle), 0, Mathf.Sin(angle));
            lineRenderer.SetPosition(0, Vector3.zero);
            lineRenderer.SetPosition(1, direction * lidarRadius);
        }
    }

    void CreateCameraVisualization()
    {
        cameraVisualization = new GameObject("Camera_Visualization");
        cameraVisualization.transform.SetParent(transform);

        // Create a pyramid to represent the camera's field of view
        GameObject cameraPyramid = new GameObject("Camera_FOV");
        cameraPyramid.transform.SetParent(cameraVisualization.transform);

        // Create pyramid lines to show camera view
        LineRenderer fovRenderer = cameraPyramid.AddComponent<LineRenderer>();
        fovRenderer.material = new Material(Shader.Find("Sprites/Default"));
        fovRenderer.color = cameraColor;
        fovRenderer.startWidth = 0.02f;
        fovRenderer.endWidth = 0.02f;

        // Set up 5 positions for pyramid: apex and 4 corners
        fovRenderer.positionCount = 5;

        // Apex at camera position
        fovRenderer.SetPosition(0, Vector3.zero);

        // Calculate corner positions based on FOV and range
        float halfFOV = cameraFOV * Mathf.Deg2Rad / 2;
        float height = cameraRange * Mathf.Tan(halfFOV);
        float width = height; // Assuming square aspect ratio for simplicity

        // Four corners of the pyramid base
        fovRenderer.SetPosition(1, new Vector3(width, height, cameraRange));
        fovRenderer.SetPosition(2, new Vector3(-width, height, cameraRange));
        fovRenderer.SetPosition(3, new Vector3(-width, -height, cameraRange));
        fovRenderer.SetPosition(4, new Vector3(width, -height, cameraRange));
    }

    void CreateIMUVisualization()
    {
        imuVisualization = new GameObject("IMU_Visualization");
        imuVisualization.transform.SetParent(transform);

        // Create a small cube to represent the IMU
        GameObject imuCube = GameObject.CreatePrimitive(PrimitiveType.Cube);
        imuCube.name = "IMU_Indicator";
        imuCube.transform.SetParent(imuVisualization.transform);
        imuCube.transform.localScale = Vector3.one * 0.05f;

        // Apply color
        Renderer renderer = imuCube.GetComponent<Renderer>();
        if (renderer != null)
        {
            renderer.material.color = imuColor;
        }

        // Remove collider since this is just for visualization
        Destroy(imuCube.GetComponent<Collider>());
    }

    IEnumerator UpdateSensorData()
    {
        while (true)
        {
            // In a real implementation, this would fetch sensor data from ROS
            // For this example, we'll simulate sensor readings
            SimulateSensorData();

            yield return new WaitForSeconds(updateRate);
        }
    }

    void SimulateSensorData()
    {
        // Simulate LiDAR data
        UpdateLiDARVisualization();

        // Simulate Camera data
        UpdateCameraVisualization();

        // Simulate IMU data
        UpdateIMUVisualization();
    }

    void UpdateLiDARVisualization()
    {
        if (lidarVisualization == null) return;

        // Animate LiDAR rays to simulate scanning
        float time = Time.time;
        for (int i = 0; i < lidarPoints; i++)
        {
            Transform rayTransform = lidarVisualization.transform.GetChild(i);
            LineRenderer lineRenderer = rayTransform.GetComponent<LineRenderer>();

            if (lineRenderer != null)
            {
                // Simulate different distances based on angle and time
                float angle = (2 * Mathf.PI * i) / lidarPoints;
                float distance = lidarRadius * (0.5f + 0.5f * Mathf.Sin(time * 3f + angle));

                Vector3 direction = new Vector3(Mathf.Cos(angle), 0, Mathf.Sin(angle));
                lineRenderer.SetPosition(0, Vector3.zero);
                lineRenderer.SetPosition(1, direction * distance);
            }
        }
    }

    void UpdateCameraVisualization()
    {
        if (cameraVisualization == null) return;

        // Animate camera visualization
        float time = Time.time;
        Transform fovTransform = cameraVisualization.transform.GetChild(0);
        LineRenderer fovRenderer = fovTransform.GetComponent<LineRenderer>();

        if (fovRenderer != null)
        {
            // Update positions to simulate movement
            float halfFOV = cameraFOV * Mathf.Deg2Rad / 2;
            float height = cameraRange * Mathf.Tan(halfFOV);
            float width = height;

            // Add slight movement to simulate camera motion
            float motion = 0.1f * Mathf.Sin(time * 2f);

            fovRenderer.SetPosition(0, Vector3.zero);
            fovRenderer.SetPosition(1, new Vector3(width + motion, height + motion, cameraRange));
            fovRenderer.SetPosition(2, new Vector3(-width - motion, height + motion, cameraRange));
            fovRenderer.SetPosition(3, new Vector3(-width - motion, -height - motion, cameraRange));
            fovRenderer.SetPosition(4, new Vector3(width + motion, -height - motion, cameraRange));
        }
    }

    void UpdateIMUVisualization()
    {
        if (imuVisualization == null) return;

        // Animate IMU visualization to show sensor activity
        float time = Time.time;
        Transform imuTransform = imuVisualization.transform.GetChild(0);

        // Add subtle pulsing to indicate IMU activity
        float scale = 0.05f + 0.01f * Mathf.Sin(time * 5f);
        imuTransform.localScale = Vector3.one * scale;

        // Add rotation to visualize orientation changes
        imuTransform.Rotate(Vector3.one * Mathf.Sin(time * 2f) * 10f);
    }

    // Method to update LiDAR visualization with real sensor data (placeholder)
    public void UpdateLiDARData(float[] ranges)
    {
        if (lidarVisualization == null || ranges == null) return;

        for (int i = 0; i < Mathf.Min(ranges.Length, lidarPoints); i++)
        {
            Transform rayTransform = lidarVisualization.transform.GetChild(i);
            LineRenderer lineRenderer = rayTransform.GetComponent<LineRenderer>();

            if (lineRenderer != null)
            {
                float angle = (2 * Mathf.PI * i) / lidarPoints;
                Vector3 direction = new Vector3(Mathf.Cos(angle), 0, Mathf.Sin(angle));
                lineRenderer.SetPosition(0, Vector3.zero);
                lineRenderer.SetPosition(1, direction * Mathf.Min(ranges[i], lidarRadius));
            }
        }
    }

    // Method to update Camera visualization with real sensor data (placeholder)
    public void UpdateCameraData(Texture2D imageTexture)
    {
        // In a real implementation, this would update a material with the camera image
        // For this example, we'll just log that camera data was received
        Debug.Log("Camera data received with dimensions: " +
                  (imageTexture != null ? imageTexture.width + "x" + imageTexture.height : "null"));
    }

    // Method to update IMU visualization with real sensor data (placeholder)
    public void UpdateIMUData(Vector3 orientation, Vector3 angularVelocity, Vector3 linearAcceleration)
    {
        if (imuVisualization == null) return;

        Transform imuTransform = imuVisualization.transform.GetChild(0);

        // Apply orientation to the IMU indicator
        imuTransform.rotation = Quaternion.Euler(orientation * Mathf.Rad2Deg);
    }

    // Method to get current sensor data from ROS (placeholder)
    public void RequestSensorData()
    {
        // This would initiate a request for sensor data from ROS
        Debug.Log("Requesting sensor data from ROS for robot: " + robotName);
    }
}