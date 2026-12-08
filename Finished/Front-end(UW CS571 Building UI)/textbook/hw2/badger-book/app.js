const studentInfos = [];

function buildStudents(students) {
	// TODO This function is just a suggestion! I would suggest calling it after
	//      fetching the data or performing a search. It should populate the
	//      index.html with student data by using createElement and appendChild.

	const numStudents = students.length;
	document.getElementById("num-results").textContent = numStudents;
	const studentsContainer = document.getElementById("students");
	studentsContainer.replaceChildren(); 
	for (let student of students) {
		studentsContainer.appendChild(student.element);
	}
}

function handleSearch(e) {
	e?.preventDefault(); // You can ignore this; prevents the default form submission!

	// TODO Implement the search
	const name = document.getElementById("search-name");
	const major = document.getElementById("search-major");
	const interest = document.getElementById("search-interest");
	let filteredStudents = studentInfos.filter(student => {
		const nameMatch = !student.name || student.name.toLowerCase().includes(name.value.toLowerCase());
		const majorMatch = !student.major || student.major.toLowerCase().includes(major.value.toLowerCase());
		const interestMatch = !student.interests || student.interests.some(i => i.toLowerCase().includes(interest.value.toLowerCase()));
		return nameMatch && majorMatch && interestMatch;
	});
	buildStudents(filteredStudents);
}


function init(){
	fetch("https://cs571.org/rest/s25/hw2/students", 
		{
			headers: {
				"X-CS571-ID": "bid_df319f0ff2af8b6bb6985d5b13bf101c6a32ec1eb74cd658624ef631d9c9d142"
			}
		})
		.then(res => res.json())
		.then(data => {
			// Process the student data and update the DOM
			const students = data;
			for (let student of students) {
				const studentList = document.createElement("div");
				studentInfos.push({
					name: student.name.first + " " + student.name.last,
					major: student.major,
					credits: student.credits,
					interests: student.interests,
					element: studentList
				})
				studentList.classList.add(
					"col-xs-12",
					"col-sm-12",
					"col-md-6",
					"col-lg-4",
					"col-xl-3",
					);
				const studentName = document.createElement("h1");
				studentName.textContent = student.name.first + " " + student.name.last;
				const major = document.createElement("h4");
				major.textContent = student.major;
				const credits = document.createElement("p");
				credits.textContent = `${student.name.first} is taking ${student.credits} credits.`;
				const interests = document.createElement("p");
				interests.textContent = `They have ${student.interests.length} interests including ...`;
				const interestList = document.createElement("ul");
				for (let interest of student.interests) {
					const interestItem = document.createElement("li");
					interestItem.textContent = interest;
					interestList.appendChild(interestItem);
				}
				studentList.appendChild(studentName);
				studentList.appendChild(major);
				studentList.appendChild(credits);
				studentList.appendChild(interests);
				studentList.appendChild(interestList);
			}
			buildStudents(studentInfos);
		})
		.catch(err => {
			console.error("Error fetching student data:", err);
		});
}


document.getElementById("search-btn").addEventListener("click", handleSearch);
init();