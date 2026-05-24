/**
 * API Service for Student Management
 * Handles all API calls related to students
 */

const API_BASE_URL = '/api';

/**
 * Fetch all students from the database
 * @returns {Promise<{data: Array, source: string}>}
 */
export const fetchStudents = async () => {
  const response = await fetch(`${API_BASE_URL}/data`);
  
  if (!response.ok) {
    throw new Error(`HTTP error! status: ${response.status}`);
  }
  
  return await response.json();
};

/**
 * Add a new student
 * @param {string} studentName - The student's name
 * @param {string} studentEmail - The student's email
 * @returns {Promise<{message: string, id: number}>}
 */
export const addStudent = async (studentName, studentEmail) => {
  const response = await fetch(
    `${API_BASE_URL}/add_student?student_name=${encodeURIComponent(studentName)}&student_email=${encodeURIComponent(studentEmail)}`,
    { method: 'POST' }
  );
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to add student');
  }
  
  return await response.json();
};

/**
 * Update an existing student
 * @param {number} studentId - The student's ID
 * @param {string} studentName - The updated name
 * @param {string} studentEmail - The updated email
 * @returns {Promise<{message: string}>}
 */
export const updateStudent = async (studentId, studentName, studentEmail) => {
  const response = await fetch(
    `${API_BASE_URL}/modify_student/${studentId}?student_name=${encodeURIComponent(studentName)}&student_email=${encodeURIComponent(studentEmail)}`,
    { method: 'PUT' }
  );
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to update student');
  }
  
  return await response.json();
};

/**
 * Delete a student
 * @param {number} studentId - The student's ID
 * @returns {Promise<{message: string}>}
 */
export const deleteStudent = async (studentId) => {
  const response = await fetch(
    `${API_BASE_URL}/delete_student/${studentId}`,
    { method: 'DELETE' }
  );
  
  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || 'Failed to delete student');
  }
  
  return await response.json();
};