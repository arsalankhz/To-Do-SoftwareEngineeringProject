from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import TaskForm
from .models import Task


# =========================================================
# 1. MODEL TESTS
# =========================================================

class TaskModelTests(TestCase):

    def test_task_defaults_to_pending(self):
        task = Task.objects.create(title="Read a book")

        self.assertEqual(task.status, "pending")
        self.assertIsNone(task.completed_at)
        self.assertIsNotNone(task.created_at)

    def test_task_string_representation(self):
        task = Task.objects.create(title="Finish homework")

        self.assertEqual(str(task), "Finish homework")

    def test_task_is_saved_to_database(self):
        task = Task.objects.create(
            title="Learn Django",
            description="Study Django framework"
        )

        saved_task = Task.objects.get(pk=task.pk)

        self.assertEqual(saved_task.title, "Learn Django")
        self.assertEqual(
            saved_task.description,
            "Study Django framework"
        )

    def test_created_at_is_automatically_set(self):
        before_creation = timezone.now()

        task = Task.objects.create(title="Test timestamp")

        after_creation = timezone.now()

        self.assertGreaterEqual(
            task.created_at,
            before_creation
        )
        self.assertLessEqual(
            task.created_at,
            after_creation
        )

    def test_pending_task_has_no_completion_timestamp(self):
        task = Task.objects.create(
            title="Pending task",
            status="pending"
        )

        self.assertIsNone(task.completed_at)

    def test_completed_task_can_have_completion_timestamp(self):
        completion_time = timezone.now()

        task = Task.objects.create(
            title="Completed task",
            status="completed",
            completed_at=completion_time
        )

        self.assertEqual(task.status, "completed")
        self.assertEqual(task.completed_at, completion_time)


# =========================================================
# 2. FORM TESTS
# =========================================================

class TaskFormTests(TestCase):

    def test_valid_form_creates_task(self):
        form = TaskForm(data={
            "title": "Prepare presentation",
            "description": "Prepare the slides for class.",
        })

        self.assertTrue(form.is_valid())

        task = form.save()

        self.assertEqual(task.title, "Prepare presentation")
        self.assertEqual(
            task.description,
            "Prepare the slides for class."
        )

    def test_title_is_required(self):
        form = TaskForm(data={
            "title": "",
            "description": "A task without a title.",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_title_with_two_characters_is_invalid(self):
        form = TaskForm(data={
            "title": "AB",
            "description": "Valid description",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_title_with_three_characters_is_valid(self):
        form = TaskForm(data={
            "title": "ABC",
            "description": "Valid description",
        })

        self.assertTrue(form.is_valid())

    def test_title_with_one_hundred_characters_is_valid(self):
        form = TaskForm(data={
            "title": "A" * 100,
            "description": "Valid description",
        })

        self.assertTrue(form.is_valid())

    def test_title_with_one_hundred_and_one_characters_is_invalid(self):
        form = TaskForm(data={
            "title": "A" * 101,
            "description": "Valid description",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_description_is_optional(self):
        form = TaskForm(data={
            "title": "Learn Python",
            "description": "",
        })

        self.assertTrue(form.is_valid())

    def test_description_with_four_characters_is_invalid(self):
        form = TaskForm(data={
            "title": "Learn Python",
            "description": "ABCD",
        })

        self.assertFalse(form.is_valid())
        self.assertIn("description", form.errors)

    def test_description_with_five_characters_is_valid(self):
        form = TaskForm(data={
            "title": "Learn Python",
            "description": "ABCDE",
        })

        self.assertTrue(form.is_valid())

    def test_invalid_form_does_not_save_task(self):
        form = TaskForm(data={
            "title": "AB",
            "description": "Valid description",
        })

        self.assertFalse(form.is_valid())
        self.assertEqual(Task.objects.count(), 0)

    def test_valid_form_can_be_saved_without_committing(self):
        form = TaskForm(data={
            "title": "Study Python",
            "description": "Practice Python programming",
        })

        self.assertTrue(form.is_valid())

        task = form.save(commit=False)

        self.assertIsNotNone(task)
        self.assertEqual(Task.objects.count(), 0)

        task.save()

        self.assertEqual(Task.objects.count(), 1)


# =========================================================
# 3. TASK LIST VIEW TESTS
# =========================================================

class TaskListViewTests(TestCase):

    def test_task_list_page_loads(self):
        response = self.client.get(reverse("to_do:list"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "to_do/task_list.html"
        )

    def test_task_list_displays_existing_tasks(self):
        first_task = Task.objects.create(title="First task")
        second_task = Task.objects.create(title="Second task")

        response = self.client.get(reverse("to_do:list"))

        self.assertEqual(response.status_code, 200)

        self.assertContains(response, "First task")
        self.assertContains(response, "Second task")

        self.assertEqual(
            set(response.context["tasks"]),
            {first_task, second_task}
        )

    def test_empty_task_list_page_loads(self):
        response = self.client.get(reverse("to_do:list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["tasks"].count(),
            0
        )

    def test_task_list_does_not_modify_database(self):
        task = Task.objects.create(title="Existing task")

        initial_count = Task.objects.count()

        self.client.get(reverse("to_do:list"))

        self.assertEqual(Task.objects.count(), initial_count)
        self.assertTrue(
            Task.objects.filter(pk=task.pk).exists()
        )


# =========================================================
# 4. CREATE TASK VIEW TESTS
# =========================================================

class CreateTaskViewTests(TestCase):

    def test_create_page_loads(self):
        response = self.client.get(reverse("to_do:create"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "to_do/create_task.html"
        )

    def test_valid_post_creates_task(self):
        initial_count = Task.objects.count()

        response = self.client.post(
            reverse("to_do:create"),
            {
                "title": "Submit assignment",
                "description": "Upload the final project.",
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response,
            reverse("to_do:list")
        )

        self.assertEqual(
            Task.objects.count(),
            initial_count + 1
        )

        task = Task.objects.get(title="Submit assignment")

        self.assertEqual(
            task.description,
            "Upload the final project."
        )
        self.assertEqual(task.status, "pending")
        self.assertIsNotNone(task.created_at)

    def test_invalid_post_does_not_create_task(self):
        response = self.client.post(
            reverse("to_do:create"),
            {
                "title": "",
                "description": "Missing title",
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Task.objects.exists())
        self.assertIn("title", response.context["form"].errors)

    def test_create_task_with_empty_description(self):
        response = self.client.post(
            reverse("to_do:create"),
            {
                "title": "Learn Django",
                "description": "",
            }
        )

        self.assertEqual(response.status_code, 302)

        task = Task.objects.get(title="Learn Django")

        self.assertEqual(task.description, "")

    def test_create_task_with_short_title_fails(self):
        response = self.client.post(
            reverse("to_do:create"),
            {
                "title": "AB",
                "description": "Valid description",
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Task.objects.exists())

    def test_create_task_with_maximum_valid_title(self):
        title = "A" * 100

        response = self.client.post(
            reverse("to_do:create"),
            {
                "title": title,
                "description": "Valid description",
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Task.objects.filter(title=title).exists()
        )

    def test_create_task_with_title_above_maximum_fails(self):
        title = "A" * 101

        response = self.client.post(
            reverse("to_do:create"),
            {
                "title": title,
                "description": "Valid description",
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(Task.objects.exists())


# =========================================================
# 5. EDIT TASK VIEW TESTS
# =========================================================

class EditTaskViewTests(TestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title="Original title",
            description="Original description"
        )

        self.edit_url = reverse(
            "to_do:edit",
            args=[self.task.pk]
        )

    def test_edit_page_loads(self):
        response = self.client.get(self.edit_url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "to_do/edit_task.html"
        )

    def test_edit_form_contains_existing_task_data(self):
        response = self.client.get(self.edit_url)

        self.assertEqual(
            response.context["form"].initial["title"],
            "Original title"
        )

        self.assertEqual(
            response.context["form"].initial["description"],
            "Original description"
        )

    def test_valid_post_updates_task(self):
        response = self.client.post(
            self.edit_url,
            {
                "title": "Updated title",
                "description": "Updated description",
            }
        )

        self.task.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response,
            reverse("to_do:list")
        )

        self.assertEqual(self.task.title, "Updated title")
        self.assertEqual(
            self.task.description,
            "Updated description"
        )

    def test_invalid_post_does_not_update_task(self):
        response = self.client.post(
            self.edit_url,
            {
                "title": "AB",
                "description": "Updated description",
            }
        )

        self.task.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertIn("title", response.context["form"].errors)

        self.assertEqual(self.task.title, "Original title")
        self.assertEqual(
            self.task.description,
            "Original description"
        )

    def test_edit_nonexistent_task_returns_404(self):
        response = self.client.get(
            reverse("to_do:edit", args=[999999])
        )

        self.assertEqual(response.status_code, 404)

    def test_edit_nonexistent_task_post_returns_404(self):
        response = self.client.post(
            reverse("to_do:edit", args=[999999]),
            {
                "title": "Updated title",
                "description": "Updated description",
            }
        )

        self.assertEqual(response.status_code, 404)

    def test_edit_does_not_create_another_task(self):
        initial_count = Task.objects.count()

        self.client.post(
            self.edit_url,
            {
                "title": "Updated title",
                "description": "Updated description",
            }
        )

        self.assertEqual(Task.objects.count(), initial_count)


# =========================================================
# 6. TOGGLE TASK STATUS VIEW TESTS
# =========================================================

class ToggleTaskStatusViewTests(TestCase):

    def test_pending_task_can_be_completed(self):
        task = Task.objects.create(title="Complete this task")

        response = self.client.post(
            reverse("to_do:toggle_status", args=[task.pk])
        )

        task.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(task.status, "completed")
        self.assertIsNotNone(task.completed_at)

    def test_completed_task_can_be_returned_to_pending(self):
        task = Task.objects.create(
            title="Reopen this task",
            status="completed",
            completed_at=timezone.now(),
        )

        response = self.client.post(
            reverse("to_do:toggle_status", args=[task.pk])
        )

        task.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(task.status, "pending")
        self.assertIsNone(task.completed_at)

    def test_completion_timestamp_is_recorded(self):
        task = Task.objects.create(title="Test completion time")

        before_toggle = timezone.now()

        self.client.post(
            reverse("to_do:toggle_status", args=[task.pk])
        )

        after_toggle = timezone.now()

        task.refresh_from_db()

        self.assertIsNotNone(task.completed_at)
        self.assertGreaterEqual(
            task.completed_at,
            before_toggle
        )
        self.assertLessEqual(
            task.completed_at,
            after_toggle
        )

    def test_toggle_requires_post_request(self):
        task = Task.objects.create(title="Do not toggle with GET")

        response = self.client.get(
            reverse("to_do:toggle_status", args=[task.pk])
        )

        task.refresh_from_db()

        self.assertEqual(response.status_code, 405)
        self.assertEqual(task.status, "pending")
        self.assertIsNone(task.completed_at)

    def test_toggle_nonexistent_task_returns_404(self):
        response = self.client.post(
            reverse("to_do:toggle_status", args=[999999])
        )

        self.assertEqual(response.status_code, 404)

    def test_toggle_does_not_create_another_task(self):
        task = Task.objects.create(title="Toggle task")

        initial_count = Task.objects.count()

        self.client.post(
            reverse("to_do:toggle_status", args=[task.pk])
        )

        self.assertEqual(Task.objects.count(), initial_count)


# =========================================================
# 7. DELETE TASK VIEW TESTS
# =========================================================

class DeleteTaskViewTests(TestCase):

    def test_delete_task_removes_it_from_database(self):
        task = Task.objects.create(
            title="Task to delete",
            description="This task should be deleted."
        )

        response = self.client.post(
            reverse("to_do:delete", args=[task.pk])
        )

        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response,
            reverse("to_do:list")
        )

        self.assertFalse(
            Task.objects.filter(pk=task.pk).exists()
        )

    def test_delete_nonexistent_task_returns_404(self):
        response = self.client.post(
            reverse("to_do:delete", args=[999999])
        )

        self.assertEqual(response.status_code, 404)

    def test_delete_requires_post_request(self):
        task = Task.objects.create(title="Task to protect")

        response = self.client.get(
            reverse("to_do:delete", args=[task.pk])
        )

        self.assertEqual(response.status_code, 405)

        self.assertTrue(
            Task.objects.filter(pk=task.pk).exists()
        )

    def test_delete_only_removes_selected_task(self):
        task_to_delete = Task.objects.create(
            title="Delete this task"
        )

        task_to_keep = Task.objects.create(
            title="Keep this task"
        )

        self.client.post(
            reverse("to_do:delete", args=[task_to_delete.pk])
        )

        self.assertFalse(
            Task.objects.filter(pk=task_to_delete.pk).exists()
        )

        self.assertTrue(
            Task.objects.filter(pk=task_to_keep.pk).exists()
        )


# =========================================================
# 8. DATABASE PERSISTENCE TESTS
# =========================================================

class TaskDatabaseTests(TestCase):

    def test_task_data_can_be_retrieved_after_saving(self):
        task = Task.objects.create(
            title="Database test",
            description="Testing database persistence"
        )

        retrieved_task = Task.objects.get(pk=task.pk)

        self.assertEqual(retrieved_task.title, task.title)
        self.assertEqual(
            retrieved_task.description,
            task.description
        )
        self.assertEqual(retrieved_task.status, "pending")

    def test_updated_data_is_persisted(self):
        task = Task.objects.create(title="Old title")

        task.title = "New title"
        task.save()

        retrieved_task = Task.objects.get(pk=task.pk)

        self.assertEqual(retrieved_task.title, "New title")

    def test_deleted_data_cannot_be_retrieved(self):
        task = Task.objects.create(title="Delete me")
        task_id = task.pk

        task.delete()

        self.assertFalse(
            Task.objects.filter(pk=task_id).exists()
        )

class TaskPriorityTests(TestCase):

    def test_default_priority_is_medium(self):
        """
        A task created without specifying priority
        should have Medium priority.
        """

        response = self.client.post(
            reverse('to_do:create'),
            {
                'title': 'Test Task',
                'description': 'This is a test task.',
            }
        )

        self.assertEqual(response.status_code, 302)

        task = Task.objects.get(title='Test Task')

        self.assertEqual(task.priority, 'medium')

    def test_priority_can_be_updated_to_high(self):
        """
        A task's priority should be editable
        and the new value should be saved.
        """

        task = Task.objects.create(
            title='Existing Task',
            description='This is an existing task.',
            priority='medium'
        )

        response = self.client.post(
            reverse('to_do:edit', args=[task.id]),
            {
                'title': 'Existing Task',
                'description': 'This is an existing task.',
                'priority': 'high',
            }
        )

        self.assertEqual(response.status_code, 302)

        task.refresh_from_db()

        self.assertEqual(task.priority, 'high')

    def test_task_list_displays_priority(self):
        """
        The task list should display the task's priority.
        """

        Task.objects.create(
            title='High Priority Task',
            description='This is a high priority task.',
            priority='high'
        )

        response = self.client.get(
            reverse('to_do:list')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'High')
